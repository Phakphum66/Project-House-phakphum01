from __future__ import annotations

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404, HttpRequest
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from apps.accounts.permissions import user_is_admin

from .forms import HouseDesignRequestForm
from .models import HouseDesignRequest
from .permissions import assert_can_access_design


class HouseDesignRequestListView(LoginRequiredMixin, ListView):
    model = HouseDesignRequest
    template_name = "designs/design_request_list.html"
    context_object_name = "designs"

    def get_queryset(self):
        qs = super().get_queryset().select_related("user")
        if user_is_admin(self.request.user):
            return qs
        return qs.filter(user=self.request.user)


class HouseDesignRequestDetailView(LoginRequiredMixin, DetailView):
    model = HouseDesignRequest
    template_name = "designs/design_request_detail.html"
    context_object_name = "design"

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        assert_can_access_design(self.request.user, obj)
        return obj


class HouseDesignRequestCreateView(LoginRequiredMixin, CreateView):
    model = HouseDesignRequest
    form_class = HouseDesignRequestForm
    template_name = "designs/design_request_form.html"
    success_url = reverse_lazy("designs:design_request_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class HouseDesignRequestUpdateView(LoginRequiredMixin, UpdateView):
    model = HouseDesignRequest
    form_class = HouseDesignRequestForm
    template_name = "designs/design_request_form.html"
    success_url = reverse_lazy("designs:design_request_list")

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        assert_can_access_design(self.request.user, obj)
        return obj


class HouseDesignRequestDeleteView(LoginRequiredMixin, DeleteView):
    model = HouseDesignRequest
    template_name = "designs/design_request_confirm_delete.html"
    success_url = reverse_lazy("designs:design_request_list")

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        assert_can_access_design(self.request.user, obj)
        return obj
