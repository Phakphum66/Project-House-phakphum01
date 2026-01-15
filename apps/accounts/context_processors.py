from __future__ import annotations

from apps.accounts.permissions import user_is_admin


def admin_flag(request):
    return {"is_admin": user_is_admin(getattr(request, "user", None))}
