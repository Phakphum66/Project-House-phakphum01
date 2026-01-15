from django.apps import AppConfig


class ConstructionConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.construction"

    def ready(self) -> None:
        from . import signals  # noqa: F401
