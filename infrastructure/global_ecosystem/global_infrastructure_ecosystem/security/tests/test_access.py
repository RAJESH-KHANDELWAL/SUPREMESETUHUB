import pytest

from infrastructure.global_ecosystem.global_infrastructure_ecosystem.security import AccessController, AccessDeniedError


def test_permission_assignment_and_lookup():
    controller = AccessController()
    controller.set_permissions("operator-1", {"read", "copy"})
    assert controller.has_permission("operator-1", "read")
    assert controller.get_permissions("operator-1") == {"read", "copy"}


@pytest.mark.parametrize("subject_id", ["", " operator", "operator ", "bad\nsubject", None, 7])
def test_invalid_subject_ids_are_rejected(subject_id):
    controller = AccessController()
    with pytest.raises(ValueError):
        controller.set_permissions(subject_id, {"read"})


@pytest.mark.parametrize("operations", ["read", None, 7, {"read", "unknown"}])
def test_invalid_permission_collections_or_operations_are_rejected(operations):
    controller = AccessController()
    with pytest.raises((TypeError, ValueError)):
        controller.set_permissions("operator-1", operations)


def test_unknown_or_non_string_operation_is_rejected():
    controller = AccessController()
    with pytest.raises(ValueError):
        controller.add_permission("operator-1", "execute")
    with pytest.raises(ValueError):
        controller.add_permission("operator-1", None)


def test_authorization_denies_subject_without_permission():
    controller = AccessController()
    with pytest.raises(AccessDeniedError):
        controller.authorize("operator-1", "delete")


@pytest.mark.parametrize("path", ["../secret", "folder/../../secret", r"folder\\..\\secret", "bad\x00path"])
def test_unsafe_paths_are_rejected(path):
    controller = AccessController()
    with pytest.raises(ValueError):
        controller.normalize_path(path)


@pytest.mark.parametrize("destination", [".git/config", ".github/workflows/ci.yml", "project/.git/config"])
def test_copy_to_protected_destination_is_denied(destination):
    controller = AccessController()
    controller.set_permissions("operator-1", {"copy"})
    with pytest.raises(AccessDeniedError):
        controller.authorize_destination("operator-1", "copy", destination)


def test_copy_to_regular_destination_is_allowed():
    controller = AccessController()
    controller.set_permissions("operator-1", {"copy"})
    controller.authorize_destination("operator-1", "copy", "documents/report.txt")


def test_get_permissions_returns_a_copy():
    controller = AccessController()
    controller.set_permissions("operator-1", {"read"})
    permissions = controller.get_permissions("operator-1")
    permissions.add("delete")
    assert controller.get_permissions("operator-1") == {"read"}
