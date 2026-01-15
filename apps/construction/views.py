from __future__ import annotations

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import redirect_to_login
from django.http import Http404
from django.shortcuts import resolve_url
from django.urls import reverse
from django.views.generic import CreateView, DetailView, ListView

from apps.accounts.permissions import user_is_admin

from .forms import ProgressUpdateForm
from .models import ConstructionProject, ProgressUpdate
from .permissions import assert_can_access_project


class ConstructionProjectListView(LoginRequiredMixin, ListView):
    model = ConstructionProject
    template_name = "construction/project_list.html"
    context_object_name = "projects"

    def get_queryset(self):
        qs = (
            super()
            .get_queryset()
            .select_related("quote", "quote__user", "quote__house_design")
        )
        if user_is_admin(self.request.user):
            return qs
        return qs.filter(quote__user=self.request.user)


class ConstructionProjectDetailView(LoginRequiredMixin, DetailView):
    model = ConstructionProject
    template_name = "construction/project_detail.html"
    context_object_name = "project"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related("quote", "quote__user", "quote__house_design")
            .prefetch_related("progress_updates")
        )

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        assert_can_access_project(self.request.user, obj)
        return obj


class ProgressUpdateCreateView(LoginRequiredMixin, CreateView):
    model = ProgressUpdate
    form_class = ProgressUpdateForm
    template_name = "construction/progress_update_form.html"

    def dispatch(self, request, *args, **kwargs):
        if not user_is_admin(request.user):
            login_url = resolve_url("accounts:login")
            return redirect_to_login(request.get_full_path(), login_url=login_url)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        project_id = self.kwargs.get("project_id")
        try:
            project = ConstructionProject.objects.select_related("quote", "quote__user").get(pk=project_id)
        except ConstructionProject.DoesNotExist:
            raise Http404

        form.instance.project = project
        form.instance.created_by = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("construction:project_detail", kwargs={"pk": self.object.project_id})
