from django.contrib import admin

from .models import ConstructionProject, ProgressUpdate


class ProgressUpdateInline(admin.TabularInline):
    model = ProgressUpdate
    extra = 0


@admin.register(ConstructionProject)
class ConstructionProjectAdmin(admin.ModelAdmin):
    list_display = ("id", "quote", "created_at")
    list_select_related = ("quote",)
    inlines = [ProgressUpdateInline]


@admin.register(ProgressUpdate)
class ProgressUpdateAdmin(admin.ModelAdmin):
    list_display = ("id", "project", "percent", "created_by", "created_at")
    list_select_related = ("project", "created_by")
    list_filter = ("percent",)
