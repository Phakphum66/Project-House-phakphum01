from __future__ import annotations

import logging

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.emails.service import send_event_email
from apps.emails.utils import build_site_url, get_admin_emails

from apps.quotes.models import Quote

from .models import ConstructionProject, ProgressUpdate


logger = logging.getLogger(__name__)


@receiver(post_save, sender=Quote)
def create_project_on_quote_approved(sender, instance: Quote, created: bool, **kwargs):
    # Create a construction project once the quote is approved.
    if instance.status != Quote.Status.APPROVED:
        return

    def _after_commit() -> None:
        try:
            ConstructionProject.objects.get_or_create(quote=instance)
        except Exception:
            logger.exception("Failed to create/get construction project for approved quote id=%s", instance.pk)

    transaction.on_commit(_after_commit)


@receiver(post_save, sender=ProgressUpdate)
def notify_on_progress_update(sender, instance: ProgressUpdate, created: bool, **kwargs):
    if not created:
        return

    def _after_commit() -> None:
        try:
            update = (
                ProgressUpdate.objects.select_related("project", "project__quote", "project__quote__user")
                .get(pk=instance.pk)
            )
        except ProgressUpdate.DoesNotExist:
            logger.warning("ProgressUpdate disappeared after commit; id=%s", instance.pk)
            return
        except Exception:
            logger.exception("Failed to load ProgressUpdate after commit; id=%s", instance.pk)
            return

        try:
            quote = update.project.quote

            recipients: list[str] = []
            if quote.user.email:
                recipients.append(quote.user.email)
            recipients += get_admin_emails()

            send_event_email(
                event="construction_progress_updated",
                context={
                    "quote": quote,
                    "update": update,
                    "project_detail_url": build_site_url(f"/construction/{update.project_id}/"),
                },
                recipients=list(set(recipients)),
            )
        except Exception:
            logger.exception("Failed to enqueue progress update email for update id=%s", update.pk)

    transaction.on_commit(_after_commit)
