from django.contrib import admin

from .models import Quote


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "house_design", "status", "created_at")
    list_select_related = ("user", "house_design")
    list_filter = ("status",)
    search_fields = ("user__username", "user__email", "house_design__name")
