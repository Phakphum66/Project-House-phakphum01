from __future__ import annotations

from django.http import Http404

from apps.accounts.permissions import user_is_admin


def can_access_design(user, design) -> bool:
    if user_is_admin(user):
        return True
    return bool(user.is_authenticated and design.user_id == user.id)


def assert_can_access_design(user, design) -> None:
    if not can_access_design(user, design):
        raise Http404
