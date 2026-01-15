from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from django.contrib.admin.sites import NotRegistered

from .models import Profile


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    extra = 0


class UserAdminWithProfile(UserAdmin):
    inlines = [ProfileInline]


User = get_user_model()
try:
    admin.site.unregister(User)
except NotRegistered:
    pass
admin.site.register(User, UserAdminWithProfile)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "created_at", "updated_at")
    list_select_related = ("user",)
    search_fields = ("user__username", "user__email")
    list_filter = ("role",)
