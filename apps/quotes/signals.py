from __future__ import annotations

import logging

from django.db import transaction
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from apps.emails.service import send_event_email
from apps.emails.utils import build_site_url, get_admin_emails

from .models import Quote
from .pdf import render_quote_pdf


logger = logging.getLogger(__name__)


@receiver(pre_save, sender=Quote)
def capture_previous_status(sender, instance: Quote, **kwargs):
    if not instance.pk:
        instance._previous_status = None
        return

    try:
        previous = Quote.objects.only("status").get(pk=instance.pk)
    except Quote.DoesNotExist:
        instance._previous_status = None
        return

    instance._previous_status = previous.status


@receiver(post_save, sender=Quote)
def on_quote_approved(sender, instance: Quote, created: bool, **kwargs):
    previous_status = getattr(instance, "_previous_status", None)

    # We only react on transition pending -> approved
    if instance.status != Quote.Status.APPROVED:
        return
    if previous_status == Quote.Status.APPROVED:
        return

    def _after_commit() -> None:
        try:
            quote = Quote.objects.select_related("user", "house_design").get(pk=instance.pk)
        except Quote.DoesNotExist:
            logger.warning("Quote disappeared after approval commit; id=%s", instance.pk)
            return
        except Exception:
            logger.exception("Failed to load quote after approval commit; id=%s", instance.pk)
            return

        try:
            # 1) Generate contract PDF (once)
            if not quote.contract_pdf:
                pdf_file = render_quote_pdf(quote=quote)
                quote.contract_pdf.save(
                    f"quote-{quote.pk}.pdf",
                    pdf_file,
                    save=True,
                )
        except Exception:
            logger.exception("Failed to generate/save contract PDF for quote id=%s", quote.pk)

        try:
            # 2) Notify user + admins
            recipients: list[str] = []
            if quote.user.email:
                recipients.append(quote.user.email)
            recipients += get_admin_emails()

            send_event_email(
                event="quote_approved",
                context={
                    "quote": quote,
                    "quote_detail_url": build_site_url(f"/quotes/{quote.pk}/"),
                },
                recipients=list(set(recipients)),
            )
        except Exception:
            logger.exception("Failed to enqueue quote approved email for quote id=%s", quote.pk)

    transaction.on_commit(_after_commit)
