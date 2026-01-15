from __future__ import annotations

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import redirect_to_login
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import redirect, resolve_url
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, View

from apps.accounts.permissions import user_is_admin

from .forms import QuoteRequestForm
from .models import Quote
from .permissions import assert_can_access_quote


class QuoteListView(LoginRequiredMixin, ListView):
    model = Quote
    template_name = "quotes/quote_list.html"
    context_object_name = "quotes"

    def get_queryset(self):
        qs = super().get_queryset().select_related("user", "house_design")
        if user_is_admin(self.request.user):
            return qs
        return qs.filter(user=self.request.user)


class QuoteDetailView(LoginRequiredMixin, DetailView):
    model = Quote
    template_name = "quotes/quote_detail.html"
    context_object_name = "quote"

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        assert_can_access_quote(self.request.user, obj)
        return obj


class QuoteCreateView(LoginRequiredMixin, CreateView):
    model = Quote
    form_class = QuoteRequestForm
    template_name = "quotes/quote_form.html"
    success_url = reverse_lazy("quotes:quote_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.status = Quote.Status.PENDING
        return super().form_valid(form)


class QuoteApproveView(LoginRequiredMixin, View):
    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        if not user_is_admin(request.user):
            login_url = resolve_url("accounts:login")
            return redirect_to_login(request.get_full_path(), login_url=login_url)

        try:
            quote = Quote.objects.select_related("user", "house_design").get(pk=pk)
        except Quote.DoesNotExist:
            raise Http404

        if quote.status != Quote.Status.APPROVED:
            quote.status = Quote.Status.APPROVED
            quote.save(update_fields=["status", "updated_at"])

        return redirect("quotes:quote_detail", pk=quote.pk)
