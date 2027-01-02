"""Offline checks for Adobe dns."""

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "dns", *sys.argv[1:]]))

from backend.dns.global_ecosystem.global_dns_ecosystem.adobe_dns_ecosystem.manager import endpoint_hosts


def test_hosts_are_unique_names():
    hosts = endpoint_hosts()
    assert "pdf-services.adobe.io" in hosts
    assert hosts == sorted(set(hosts))
    assert all("/" not in host and "@" not in host for host in hosts)
