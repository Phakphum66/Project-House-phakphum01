from __future__ import annotations

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import redirect_to_login
from django.http import HttpRequest
from django.shortcuts import resolve_url
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from apps.accounts.permissions import user_is_admin

from .forms import HouseDesignForm
from .models import HouseDesign


class AdminRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request: HttpRequest, *args, **kwargs):
        if not user_is_admin(request.user):
            login_url = resolve_url("accounts:login")
            return redirect_to_login(request.get_full_path(), login_url=login_url)
        return super().dispatch(request, *args, **kwargs)


class HouseDesignListView(ListView):
    model = HouseDesign
    template_name = "catalog/house_design_list.html"
    context_object_name = "designs"


class HouseDesignDetailView(DetailView):
    model = HouseDesign
    template_name = "catalog/house_design_detail.html"
    context_object_name = "design"


class HouseDesignCreateView(AdminRequiredMixin, CreateView):
    model = HouseDesign
    form_class = HouseDesignForm
    template_name = "catalog/house_design_form.html"
    success_url = reverse_lazy("catalog:house_design_list")


class HouseDesignUpdateView(AdminRequiredMixin, UpdateView):
    model = HouseDesign
    form_class = HouseDesignForm
    template_name = "catalog/house_design_form.html"
    success_url = reverse_lazy("catalog:house_design_list")


class HouseDesignDeleteView(AdminRequiredMixin, DeleteView):
    model = HouseDesign
    template_name = "catalog/house_design_confirm_delete.html"
    success_url = reverse_lazy("catalog:house_design_list")
