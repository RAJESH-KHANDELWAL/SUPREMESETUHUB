"""
MAIN BASE INFRASTRUCTURE
Central Security and Access Control

Central authorization policy for all infrastructure
filesystem and management operations.
"""


class AccessDeniedError(PermissionError):
    """Raised when a infrastructure operation is not authorized."""

    pass


class AccessController:
    """
    Central authorization controller.

    Every protected infrastructure operation should pass through
    this controller before touching the filesystem or registry.
    """

    ALLOWED_OPERATIONS = {
        "read",
        "create",
        "rename",
        "move",
        "copy",
        "delete",
        "list",
        "search",
    }

    PROTECTED_PATHS = {
        ".git",
        ".github",
    }

    PROTECTED_OPERATIONS = {
        "delete",
        "move",
        "rename",
    }

    def __init__(self):
        self._permissions: dict[str, set[str]] = {}

    @staticmethod
    def _validate_subject_id(subject_id: str) -> str:
        """Require a stable, non-empty subject identifier."""
        if (
            not isinstance(subject_id, str)
            or not subject_id
            or subject_id != subject_id.strip()
            or any(ord(char) < 32 or ord(char) == 127 for char in subject_id)
        ):
            raise ValueError("subject_id must be a non-empty trimmed string without control characters.")
        return subject_id

    # ==========================================================
    # PERMISSION MANAGEMENT
    # ==========================================================

    def set_permissions(
        self,
        subject_id: str,
        operations: set[str],
    ) -> None:
        """Assign allowed operations to a subject."""

        subject_id = self._validate_subject_id(subject_id)
        if not isinstance(operations, (set, frozenset, list, tuple)):
            raise TypeError("operations must be a set, frozenset, list or tuple.")
        validated_operations = set()
        for operation in operations:
            self._validate_operation(operation)
            validated_operations.add(operation)
        self._permissions[subject_id] = validated_operations

    def add_permission(
        self,
        subject_id: str,
        operation: str,
    ) -> None:
        """Add one permission to a subject."""

        subject_id = self._validate_subject_id(subject_id)
        self._validate_operation(operation)

        permissions = self._permissions.setdefault(
            subject_id,
            set(),
        )

        permissions.add(operation)

    def remove_permission(
        self,
        subject_id: str,
        operation: str,
    ) -> None:
        """Remove one permission from a subject."""

        subject_id = self._validate_subject_id(subject_id)
        self._validate_operation(operation)

        permissions = self._permissions.get(
            subject_id,
            set(),
        )

        permissions.discard(operation)

    def get_permissions(
        self,
        subject_id: str,
    ) -> set[str]:
        """Return a copy of subject permissions."""

        subject_id = self._validate_subject_id(subject_id)
        return set(self._permissions.get(subject_id, set()))

    # ==========================================================
    # OPERATION VALIDATION
    # ==========================================================

    def _validate_operation(
        self,
        operation: str,
    ) -> None:
        """Validate that an operation is supported."""

        if not isinstance(operation, str) or operation not in self.ALLOWED_OPERATIONS:
            raise ValueError(f"Unknown operation: {operation!r}")

    def has_permission(
        self,
        subject_id: str,
        operation: str,
    ) -> bool:
        """Check whether a subject has an operation permission."""

        if (
            not isinstance(subject_id, str)
            or not subject_id
            or subject_id != subject_id.strip()
            or any(ord(char) < 32 or ord(char) == 127 for char in subject_id)
            or not isinstance(operation, str)
            or operation not in self.ALLOWED_OPERATIONS
        ):
            return False
        return operation in self._permissions.get(subject_id, set())

    # ==========================================================
    # BASIC AUTHORIZATION
    # ==========================================================

    def authorize(
        self,
        subject_id: str,
        operation: str,
    ) -> None:
        """Authorize an operation for a subject."""

        self._validate_operation(operation)

        try:
            subject_id = self._validate_subject_id(subject_id)
        except ValueError as exc:
            raise AccessDeniedError(str(exc)) from exc

        if not self.has_permission(
            subject_id,
            operation,
        ):
            raise AccessDeniedError(
                f"Operation '{operation}' is not "
                f"allowed for subject '{subject_id}'."
            )

    # ==========================================================
    # PATH SECURITY
    # ==========================================================

    def normalize_path(
        self,
        path: str,
    ) -> str:
        """Normalize a filesystem path for policy checks."""

        if not isinstance(path, str):
            raise TypeError("path must be a string.")
        if "\x00" in path:
            raise ValueError("path cannot contain NUL characters.")
        normalized = path.replace("\\", "/").strip()
        parts = [part for part in normalized.split("/") if part not in ("", ".")]
        if ".." in parts:
            raise ValueError("path traversal is not allowed.")
        return "/".join(parts)

    def is_protected_path(
        self,
        path: str,
    ) -> bool:
        """
        Determine whether a path belongs to a protected
        infrastructure/system area.
        """

        normalized = self.normalize_path(
            path
        )

        if not normalized:
            return False

        parts = normalized.split("/")

        return any(
            part in self.PROTECTED_PATHS
            for part in parts
        )

    def authorize_path(
        self,
        subject_id: str,
        operation: str,
        path: str,
    ) -> None:
        """
        Authorize an operation against a specific path.
        """

        self.authorize(
            subject_id,
            operation,
        )

        normalized = self.normalize_path(
            path
        )

        if (
            operation in self.PROTECTED_OPERATIONS
            and self.is_protected_path(
                normalized
            )
        ):
            raise AccessDeniedError(
                f"Protected path cannot be "
                f"modified: {path}"
            )

    # ==========================================================
    # DESTINATION SECURITY
    # ==========================================================

    def authorize_destination(
        self,
        subject_id: str,
        operation: str,
        destination: str,
    ) -> None:
        """
        Authorize a destination path.

        This provides an explicit security boundary for
        rename, move and copy destinations.
        """

        self.authorize_path(
            subject_id=subject_id,
            operation=operation,
            path=destination,
        )
        if operation == "copy" and self.is_protected_path(destination):
            raise AccessDeniedError(
                f"Protected destination cannot be modified: {destination}"
            )

    # ==========================================================
    # POLICY INFORMATION
    # ==========================================================

    def policy(self) -> dict:
        """Return the current security policy."""

        return {
            "allowed_operations": sorted(
                self.ALLOWED_OPERATIONS
            ),
            "protected_paths": sorted(
                self.PROTECTED_PATHS
            ),
            "protected_operations": sorted(
                self.PROTECTED_OPERATIONS
            ),
        }

    def subject_policy(
        self,
        subject_id: str,
    ) -> dict:
        """Return effective policy information for a subject."""

        permissions = self.get_permissions(
            subject_id
        )

        return {
            "subject_id": subject_id,
            "permissions": sorted(
                permissions
            ),
            "authorized_operations": {
                operation: (
                    operation in permissions
                )
                for operation
                in sorted(
                    self.ALLOWED_OPERATIONS
                )
            },
        }


access_controller = AccessController()


__all__ = [
    "AccessDeniedError",
    "AccessController",
    "access_controller",
]
