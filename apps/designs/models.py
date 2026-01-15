from django.conf import settings
from django.db import models

from apps.utils.file_validators import validate_floor_plan_upload, validate_image_upload


class HouseDesignRequest(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="design_requests",
    )

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    # Media uploads
    image = models.ImageField(
        upload_to="designs/requests/images/",
        validators=[validate_image_upload],
    )
    floor_plan = models.FileField(
        upload_to="designs/requests/floor_plans/",
        validators=[validate_floor_plan_upload],
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} (user={self.user_id})"
