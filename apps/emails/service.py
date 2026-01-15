from __future__ import annotations

from dataclasses import dataclass
import logging

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string


logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class EmailTemplates:
    subject_template: str
    body_text_template: str
    body_html_template: str | None = None


TEMPLATES: dict[str, EmailTemplates] = {
    "design_submitted": EmailTemplates(
        subject_template="emails/subjects/design_submitted.txt",
        body_text_template="emails/bodies/design_submitted.txt",
        body_html_template="emails/bodies/design_submitted.html",
    ),
    "quote_approved": EmailTemplates(
        subject_template="emails/subjects/quote_approved.txt",
        body_text_template="emails/bodies/quote_approved.txt",
        body_html_template="emails/bodies/quote_approved.html",
    ),
    "construction_progress_updated": EmailTemplates(
        subject_template="emails/subjects/construction_progress_updated.txt",
        body_text_template="emails/bodies/construction_progress_updated.txt",
        body_html_template="emails/bodies/construction_progress_updated.html",
    ),
}


def send_event_email(*, event: str, context: dict, recipients: list[str]) -> None:
    """Send an email for a named event using templates.

    Email backend is configured in settings (dev uses console backend).
    """

    recipients = [r for r in recipients if r]
    if not recipients:
        return

    tpl = TEMPLATES.get(event)
    if not tpl:
        return

    subject = render_to_string(tpl.subject_template, context).strip().replace("\n", " ")
    body_text = render_to_string(tpl.body_text_template, context)

    from_email = getattr(settings, "DEFAULT_FROM_EMAIL", None) or "no-reply@example.com"

    msg = EmailMultiAlternatives(subject=subject, body=body_text, from_email=from_email, to=recipients)

    if tpl.body_html_template:
        body_html = render_to_string(tpl.body_html_template, context)
        msg.attach_alternative(body_html, "text/html")

    fail_silently = bool(getattr(settings, "EMAIL_FAIL_SILENTLY", True))
    try:
        msg.send(fail_silently=fail_silently)
    except Exception:
        # Keep behavior stable (do not break requests/signals), but make failures observable.
        logger.exception("Failed to send email event=%s to=%s", event, recipients)
