from __future__ import annotations

from django.conf import settings
from django.db import models
from django.core.validators import MaxValueValidator

from apps.utils.file_validators import validate_image_upload

from apps.quotes.models import Quote


class ConstructionProject(models.Model):
    quote = models.OneToOneField(
        Quote,
        on_delete=models.PROTECT,
        related_name="construction_project",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"ConstructionProject(id={self.id}, quote={self.quote_id})"


class ProgressUpdate(models.Model):
    project = models.ForeignKey(
        ConstructionProject,
        on_delete=models.CASCADE,
        related_name="progress_updates",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="construction_progress_updates",
    )

    percent = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)])
    note = models.TextField(blank=True)
    image = models.ImageField(
        upload_to="construction/progress/images/",
        blank=True,
        validators=[validate_image_upload],
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"ProgressUpdate(project={self.project_id}, percent={self.percent})"
