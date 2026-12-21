import subprocess

import pytest

from backend.network.global_ecosystem.global_network_ecosystem.global_hotspot_network_ecosystem.service_lifecycle import (
    LinuxSystemdServiceManager, ServiceLifecycleError,
)


class FakeRunner:
    def __init__(self, active=None, fail_on=None):
        self.active = set(active or ())
        self.fail_on = fail_on
        self.calls = []

    def __call__(self, command, **kwargs):
        self.calls.append((tuple(command), kwargs))
        verb = command[1]
        service = command[3].removesuffix(".service") if verb == "is-active" else command[2].removesuffix(".service")
        if verb == "is-active":
            return subprocess.CompletedProcess(command, 0 if service in self.active else 3, "", "")
        if self.fail_on == (verb, service):
            return subprocess.CompletedProcess(command, 1, "", "simulated failure")
        if verb == "start":
            self.active.add(service)
        elif verb == "stop":
            self.active.discard(service)
        return subprocess.CompletedProcess(command, 0, "", "")


def manager(runner, system="Linux"):
    return LinuxSystemdServiceManager(
        system_name=system, which=lambda name: "/usr/bin/systemctl", run=runner
    )


def test_dry_run_is_default_and_executes_no_commands():
    runner = FakeRunner()
    result = manager(runner).apply(True)
    assert result.status == "dry_run"
    assert [item[0][1] for item in result.commands] == ["start", "start"]
    assert runner.calls == []


def test_real_change_requires_explicit_confirmation():
    runner = FakeRunner()
    with pytest.raises(PermissionError):
        manager(runner).apply(True, dry_run=False)
    assert runner.calls == []


def test_start_orders_hostapd_before_dnsmasq():
    runner = FakeRunner()
    result = manager(runner).apply(True, confirm=True, dry_run=False)
    assert result.status == "applied"
    assert runner.active == {"hostapd", "dnsmasq"}
    assert [call[0][1] for call in runner.calls if call[0][1] != "is-active"] == ["start", "start"]


def test_stop_orders_dnsmasq_before_hostapd():
    runner = FakeRunner(active={"hostapd", "dnsmasq"})
    manager(runner).apply(False, confirm=True, dry_run=False)
    assert runner.active == set()
    assert [call[0][2] for call in runner.calls if call[0][1] == "stop"] == [
        "dnsmasq.service", "hostapd.service"
    ]


def test_failed_start_rolls_back_only_services_started_by_transaction():
    runner = FakeRunner(fail_on=("start", "dnsmasq"))
    with pytest.raises(ServiceLifecycleError, match="systemctl start failed"):
        manager(runner).apply(True, confirm=True, dry_run=False)
    assert runner.active == set()
    verbs = [(call[0][1], call[0][2]) for call in runner.calls]
    assert verbs[-1] == ("stop", "hostapd.service")


def test_unknown_prior_state_refuses_change():
    class UnknownRunner:
        def __call__(self, command, **kwargs):
            return subprocess.CompletedProcess(command, 1, "", "error")
    with pytest.raises(ServiceLifecycleError, match="unknown"):
        manager(UnknownRunner()).apply(True, confirm=True, dry_run=False)


def test_success_exit_is_verified_before_transaction_is_reported_applied():
    class NoStartRunner(FakeRunner):
        def __call__(self, command, **kwargs):
            if command[1] == "start":
                self.calls.append((tuple(command), kwargs))
                return subprocess.CompletedProcess(command, 0, "", "")
            return super().__call__(command, **kwargs)

    runner = NoStartRunner()
    with pytest.raises(ServiceLifecycleError, match="state verification failed"):
        manager(runner).apply(True, confirm=True, dry_run=False)
    assert runner.active == set()


def test_rejects_unapproved_service_name():
    with pytest.raises(ServiceLifecycleError, match="only unique"):
        manager(FakeRunner()).apply(True, ("sshd",), confirm=True, dry_run=False)


def test_non_linux_provider_is_explicitly_unsupported():
    with pytest.raises(ServiceLifecycleError, match="only on Linux"):
        manager(FakeRunner(), system="Windows").apply(True, confirm=True, dry_run=False)


def test_commands_never_use_a_shell_and_have_fixed_unit_names():
    runner = FakeRunner()
    manager(runner).apply(True, confirm=True, dry_run=False)
    assert all(call[1].get("shell") is False for call in runner.calls)
    assert all(call[0][-1] in {"hostapd.service", "dnsmasq.service"} for call in runner.calls)


def test_failed_stop_that_changed_state_is_compensated():
    class StopThenFailRunner(FakeRunner):
        def __call__(self, command, **kwargs):
            if command[1] == "stop" and command[2] == "dnsmasq.service":
                self.calls.append((tuple(command), kwargs))
                self.active.discard("dnsmasq")
                return subprocess.CompletedProcess(command, 1, "", "partial failure")
            return super().__call__(command, **kwargs)

    runner = StopThenFailRunner(active={"hostapd", "dnsmasq"})
    with pytest.raises(ServiceLifecycleError, match="systemctl stop failed"):
        manager(runner).apply(False, confirm=True, dry_run=False)
    assert runner.active == {"hostapd", "dnsmasq"}
    assert runner.calls[-1][0][1:] == ("start", "dnsmasq.service")


def test_rollback_success_exit_is_verified_against_previous_state():
    class RollbackDoesNotRestoreRunner(FakeRunner):
        def __init__(self):
            super().__init__()
            self.probe_count = 0

        def __call__(self, command, **kwargs):
            verb = command[1]
            if verb == "start":
                self.calls.append((tuple(command), kwargs))
                self.active.add("hostapd")
                return subprocess.CompletedProcess(command, 0, "", "")
            if verb == "is-active" and command[3] == "hostapd.service":
                self.calls.append((tuple(command), kwargs))
                self.probe_count += 1
                # Initial state is inactive; after start, simulate a stale
                # inactive probe to force compensation; after rollback, report
                # active because the stop command below lied about success.
                return subprocess.CompletedProcess(
                    command, 0 if self.probe_count >= 3 else 3, "", ""
                )
            if verb == "stop" and command[2] == "hostapd.service":
                self.calls.append((tuple(command), kwargs))
                return subprocess.CompletedProcess(command, 0, "", "")
            return super().__call__(command, **kwargs)

    runner = RollbackDoesNotRestoreRunner()
    with pytest.raises(ServiceLifecycleError, match="rollback failed for: hostapd"):
        manager(runner).apply(True, ("hostapd",), confirm=True, dry_run=False)
    assert runner.active == {"hostapd"}


def test_failed_command_with_unknown_post_state_still_attempts_compensation():
    class UnknownAfterFailedStartRunner(FakeRunner):
        def __init__(self):
            super().__init__()
            self.unknown_probe_pending = False

        def __call__(self, command, **kwargs):
            verb = command[1]
            if verb == "start":
                self.calls.append((tuple(command), kwargs))
                self.active.add("hostapd")
                self.unknown_probe_pending = True
                return subprocess.CompletedProcess(command, 1, "", "partial failure")
            if verb == "is-active" and command[3] == "hostapd.service" and self.unknown_probe_pending:
                self.calls.append((tuple(command), kwargs))
                self.unknown_probe_pending = False
                return subprocess.CompletedProcess(command, 4, "", "state unavailable")
            return super().__call__(command, **kwargs)

    runner = UnknownAfterFailedStartRunner()
    with pytest.raises(ServiceLifecycleError, match="systemctl start failed"):
        manager(runner).apply(True, ("hostapd",), confirm=True, dry_run=False)
    assert runner.active == set()
    assert any(call[0][1:] == ("stop", "hostapd.service") for call in runner.calls)

    
def test_timeout_after_partial_start_with_unknown_state_is_compensated():
    class TimeoutAfterPartialStartRunner(FakeRunner):
        def __init__(self):
            super().__init__()
            self.unknown_probe_pending = False

        def __call__(self, command, **kwargs):
            verb = command[1]
            if verb == "start" and command[2] == "hostapd.service":
                self.calls.append((tuple(command), kwargs))
                self.active.add("hostapd")
                self.unknown_probe_pending = True
                raise subprocess.TimeoutExpired(command, timeout=30)
            if verb == "is-active" and command[3] == "hostapd.service" and self.unknown_probe_pending:
                self.calls.append((tuple(command), kwargs))
                self.unknown_probe_pending = False
                return subprocess.CompletedProcess(command, 4, "", "state unavailable")
            return super().__call__(command, **kwargs)

    runner = TimeoutAfterPartialStartRunner()
    with pytest.raises(ServiceLifecycleError, match="did not return reliably"):
        manager(runner).apply(True, ("hostapd",), confirm=True, dry_run=False)
    assert runner.active == set()
    assert any(call[0][1:] == ("stop", "hostapd.service") for call in runner.calls)
