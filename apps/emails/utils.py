from __future__ import annotations

from django.conf import settings
from django.contrib.auth import get_user_model


def get_admin_emails() -> list[str]:
    """Return admin/staff recipient emails.

    Priority:
    1) is_staff users (recommended for real admin access)
    2) users in group name 'admin'
    """

    User = get_user_model()
    qs = User.objects.filter(is_active=True).exclude(email="")

    staff_emails = list(qs.filter(is_staff=True).values_list("email", flat=True))
    if staff_emails:
        return staff_emails

    return list(qs.filter(groups__name="admin").values_list("email", flat=True).distinct())


def build_site_url(path: str) -> str:
    """Return an absolute URL when settings.SITE_URL is set, otherwise return the path.

    Keeps dev behavior unchanged while enabling production-ready links in emails.
    """

    base = getattr(settings, "SITE_URL", "") or ""
    if not base:
        return path
    if not path.startswith("/"):
        path = "/" + path
    return f"{base}{path}"
