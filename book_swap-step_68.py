# === Stage 68: Роли доступа ===
# Project: BookSwap
"""BookSwap stage 68: simple roles and permission checks before mutation."""


class Role:
    """A permission role that grants a set of allowed actions."""

    def __init__(self, name, allowed_actions):
        self.name = name
        self.allowed_actions = set(allowed_actions)

    def can(self, action):
        return action in self.allowed_actions

    def __repr__(self):
        return f"Role({self.name!r}, actions={self.allowed_actions})"


READER = Role("reader", {"view_book", "view_participant", "view_request", "view_shelf"})
EDITOR = Role("editor", {"view_book", "view_participant", "view_request",
                         "view_shelf", "edit_book", "edit_participant", "edit_request"})


class PermissionError(Exception):
    """Raised when a caller lacks the role required for an action."""

    def __init__(self, action, caller_role):
        self.action = action
        self.caller_role = caller_role
        super().__init__(
            f"Permission denied: role {caller_role.name!r} cannot {action}."
        )


def require_role(caller_role, action, available_roles):
    """Return True if the caller has the action, else raise PermissionError."""
    if caller_role is None:
        raise PermissionError(action, caller_role)
    if not caller_role.can(action):
        raise PermissionError(action, caller_role)
    return True


def authorize(caller_role, action, available_roles):
    """Convenience wrapper: validate the action and return the role unchanged."""
    require_role(caller_role, action, available_roles)
    return caller_role
