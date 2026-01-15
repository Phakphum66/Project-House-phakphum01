from django import forms

from .models import ChatRoom, Message


class ChatRoomCreateForm(forms.ModelForm):
    class Meta:
        model = ChatRoom
        fields = ["name"]


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 3}),
        }
