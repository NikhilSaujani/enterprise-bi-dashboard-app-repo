from .config import ROLE_PERMISSIONS


def is_allowed(role: str, feature: str) -> bool:
    """Check whether a given role may view or export a report feature."""
    return feature in ROLE_PERMISSIONS.get(role.lower(), [])


def allowed_features(role: str) -> list[str]:
    """List allowed dashboard features for a role."""
    return ROLE_PERMISSIONS.get(role.lower(), [])
