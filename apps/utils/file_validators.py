from __future__ import annotations

import os
from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError


def _max_mb(setting_name: str, default_mb: int) -> int:
    return int(getattr(settings, setting_name, default_mb))


def validate_file_size(file, *, max_mb_setting: str, default_mb: int) -> None:
    if not file:
        return
    max_bytes = _max_mb(max_mb_setting, default_mb) * 1024 * 1024
    if getattr(file, "size", 0) > max_bytes:
        raise ValidationError(f"File too large. Max {max_bytes // (1024 * 1024)} MB")


def validate_allowed_extensions(file, *, allowed_exts: set[str]) -> None:
    if not file:
        return
    name = getattr(file, "name", "")
    ext = Path(name).suffix.lower().lstrip(".")
    if ext not in allowed_exts:
        raise ValidationError(f"Unsupported file type. Allowed: {', '.join(sorted(allowed_exts))}")


def validate_image_content(file) -> None:
    if not file:
        return

    # Django ImageField does validation in forms, but model-level validation can still be useful.
    try:
        from PIL import Image

        file.seek(0)
        img = Image.open(file)
        img.verify()
    except Exception as exc:
        raise ValidationError("Invalid image file") from exc
    finally:
        try:
            file.seek(0)
        except Exception:
            pass


# Convenience wrappers

def validate_image_upload(file) -> None:
    validate_file_size(file, max_mb_setting="MAX_IMAGE_UPLOAD_MB", default_mb=5)
    validate_allowed_extensions(file, allowed_exts={"jpg", "jpeg", "png", "webp"})
    validate_image_content(file)


def validate_floor_plan_upload(file) -> None:
    # Keep permissive to avoid breaking existing flows; accept common formats.
    validate_file_size(file, max_mb_setting="MAX_FILE_UPLOAD_MB", default_mb=15)
    validate_allowed_extensions(file, allowed_exts={"pdf", "jpg", "jpeg", "png"})


def validate_pdf_upload(file) -> None:
    validate_file_size(file, max_mb_setting="MAX_PDF_UPLOAD_MB", default_mb=15)
    validate_allowed_extensions(file, allowed_exts={"pdf"})
