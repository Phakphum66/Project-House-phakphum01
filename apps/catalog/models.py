from django.db import models

from apps.utils.file_validators import validate_floor_plan_upload, validate_image_upload


class HouseDesign(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    cover = models.ImageField(
        upload_to="catalog/house_designs/covers/",
        validators=[validate_image_upload],
    )
    floor_plan = models.FileField(
        upload_to="catalog/house_designs/floor_plans/",
        validators=[validate_floor_plan_upload],
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.name
