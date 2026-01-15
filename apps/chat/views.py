from __future__ import annotations

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, ListView

from apps.accounts.permissions import user_is_admin

from .forms import ChatRoomCreateForm, MessageForm
from .models import ChatRoom, Message
from .permissions import assert_can_access_room


class ChatRoomListView(LoginRequiredMixin, ListView):
    model = ChatRoom
    template_name = "chat/room_list.html"
    context_object_name = "rooms"

    def get_queryset(self):
        qs = super().get_queryset().prefetch_related("participants")
        if user_is_admin(self.request.user):
            return qs
        return qs.filter(participants=self.request.user).distinct()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["is_admin"] = user_is_admin(self.request.user)
        return ctx


class ChatRoomCreateView(LoginRequiredMixin, CreateView):
    model = ChatRoom
    form_class = ChatRoomCreateForm
    template_name = "chat/room_form.html"
    success_url = reverse_lazy("chat:room_list")

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        resp = super().form_valid(form)
        # Ensure creator is a participant
        self.object.participants.add(self.request.user)
        return resp


@login_required
def room_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
    try:
        room = ChatRoom.objects.prefetch_related("participants", "messages", "messages__sender").get(pk=pk)
    except ChatRoom.DoesNotExist:
        raise Http404

    assert_can_access_room(request.user, room)

    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            Message.objects.create(
                room=room,
                sender=request.user,
                content=form.cleaned_data["content"],
            )
            return redirect("chat:room_detail", pk=room.pk)
    else:
        form = MessageForm()

    return render(
        request,
        "chat/room_detail.html",
        {
            "room": room,
            "messages": room.messages.all(),
            "form": form,
            "is_admin": user_is_admin(request.user),
        },
    )
