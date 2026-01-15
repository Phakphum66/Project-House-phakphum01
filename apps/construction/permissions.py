from __future__ import annotations

from django.http import Http404

from apps.accounts.permissions import user_is_admin


def can_access_project(user, project) -> bool:
    if user_is_admin(user):
        return True

    if not user.is_authenticated:
        return False

    # Project is tied to quote -> quote.user
    return project.quote.user_id == user.id


def assert_can_access_project(user, project) -> None:
    if not can_access_project(user, project):
        raise Http404
