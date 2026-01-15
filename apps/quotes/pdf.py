from __future__ import annotations

from io import BytesIO
import logging

from django.core.files.base import ContentFile
from django.template.loader import get_template


logger = logging.getLogger(__name__)


def render_quote_pdf(*, quote, template_name: str = "quotes/contract_pdf.html") -> ContentFile:
    """Render a Quote into a PDF file (bytes).

    Uses xhtml2pdf to convert HTML to PDF.
    """

    try:
        # Lazy import so the project can start even if PDF deps are missing.
        from xhtml2pdf import pisa
    except Exception:
        logger.exception("PDF dependency missing; returning empty PDF for quote id=%s", getattr(quote, "pk", None))
        return ContentFile(b"", name="contract.pdf")

    try:
        template = get_template(template_name)
        html = template.render({"quote": quote})
    except Exception:
        logger.exception("PDF template render failed; returning empty PDF for quote id=%s", getattr(quote, "pk", None))
        return ContentFile(b"", name="contract.pdf")

    try:
        output = BytesIO()
        pisa_status = pisa.CreatePDF(src=html, dest=output, encoding="UTF-8")
    except Exception:
        logger.exception("PDF generation crashed; returning empty PDF for quote id=%s", getattr(quote, "pk", None))
        return ContentFile(b"", name="contract.pdf")

    if getattr(pisa_status, "err", False):
        logger.warning("PDF generation failed for quote id=%s", getattr(quote, "pk", None))
        return ContentFile(b"", name="contract.pdf")

    return ContentFile(output.getvalue(), name="contract.pdf")
