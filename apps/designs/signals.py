from __future__ import annotations

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.emails.service import send_event_email
from apps.emails.utils import build_site_url, get_admin_emails

from .models import HouseDesignRequest


@receiver(post_save, sender=HouseDesignRequest)
def notify_admin_on_new_design(sender, instance: HouseDesignRequest, created: bool, **kwargs):
    if not created:
        return

    def _after_commit() -> None:
        send_event_email(
            event="design_submitted",
            context={
                "user": instance.user,
                "design": instance,
                "designs_list_url": build_site_url("/designs/"),
            },
            recipients=get_admin_emails(),
        )

    transaction.on_commit(_after_commit)
