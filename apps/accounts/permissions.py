from __future__ import annotations

from collections.abc import Callable
from functools import wraps

from django.contrib.auth.models import AnonymousUser
from django.contrib.auth.views import redirect_to_login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import resolve_url


def user_is_admin(user) -> bool:
    if not user or isinstance(user, AnonymousUser) or not user.is_authenticated:
        return False

    # Django admin access is controlled by is_staff; we also support role/group checks
    if getattr(user, "is_staff", False) or getattr(user, "is_superuser", False):
        return True

    if user.groups.filter(name="admin").exists():
        return True

    profile = getattr(user, "profile", None)
    return bool(profile and getattr(profile, "role", None) == "admin")


def admin_required(view_func: Callable[[HttpRequest], HttpResponse]):
    @wraps(view_func)
    def _wrapped(request: HttpRequest, *args, **kwargs):
        if not user_is_admin(request.user):
            login_url = resolve_url("accounts:login")
            return redirect_to_login(request.get_full_path(), login_url=login_url)
        return view_func(request, *args, **kwargs)

    return _wrapped
