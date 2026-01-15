from __future__ import annotations

from django.http import Http404

from apps.accounts.permissions import user_is_admin


def can_access_room(user, room) -> bool:
    if user_is_admin(user):
        return True
    if not user.is_authenticated:
        return False
    return room.participants.filter(pk=user.pk).exists()


def assert_can_access_room(user, room) -> None:
    if not can_access_room(user, room):
        raise Http404
