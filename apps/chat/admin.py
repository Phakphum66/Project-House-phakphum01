from django.contrib import admin

from .models import ChatRoom, Message


class MessageInline(admin.TabularInline):
    model = Message
    extra = 0


@admin.register(ChatRoom)
class ChatRoomAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_by", "created_at")
    list_select_related = ("created_by",)
    filter_horizontal = ("participants",)
    inlines = [MessageInline]


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("id", "room", "sender", "created_at")
    list_select_related = ("room", "sender")
    search_fields = ("content",)
