from .models import AccessRule

def check_permission(user, element_name, action):
    rule = AccessRule.objects.filter(
        role=user.role,
        element__name=element_name
    ).first()

    if not rule:
        return False

    return getattr(rule, f"{action}_permission")
