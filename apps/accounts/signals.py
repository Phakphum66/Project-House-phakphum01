from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.db.models.signals import post_migrate, post_save
from django.dispatch import receiver

from .models import Profile


@receiver(post_save, sender=get_user_model())
def create_profile_for_user(sender, instance, created, **kwargs):
    if not created:
        return

    # Default: user role
    Profile.objects.create(user=instance, role=Profile.Role.USER)

    # Ensure default group membership
    user_group, _ = Group.objects.get_or_create(name=Profile.Role.USER)
    instance.groups.add(user_group)


@receiver(post_migrate)
def ensure_default_groups(sender, **kwargs):
    if getattr(sender, "name", None) != "apps.accounts":
        return
    # Create base groups for role separation
    Group.objects.get_or_create(name=Profile.Role.ADMIN)
    Group.objects.get_or_create(name=Profile.Role.USER)
