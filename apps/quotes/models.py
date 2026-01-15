from django.conf import settings
from django.db import models

from apps.catalog.models import HouseDesign
from apps.utils.file_validators import validate_pdf_upload


class Quote(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="quotes",
    )
    house_design = models.ForeignKey(
        HouseDesign,
        on_delete=models.PROTECT,
        related_name="quotes",
    )

    notes = models.TextField(blank=True)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    # Generated document
    contract_pdf = models.FileField(
        upload_to="quotes/contracts/",
        blank=True,
        validators=[validate_pdf_upload],
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Quote(id={self.id}, user={self.user_id}, status={self.status})"
