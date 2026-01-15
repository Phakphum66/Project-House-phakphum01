from __future__ import annotations

from django.contrib.auth import get_user_model
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from apps.accounts.permissions import admin_required
from apps.construction.models import ConstructionProject
from apps.quotes.models import Quote


@admin_required
def dashboard_view(request: HttpRequest) -> HttpResponse:
    User = get_user_model()

    context = {
        "user_count": User.objects.count(),
        "quote_count": Quote.objects.count(),
        "quote_pending_count": Quote.objects.filter(status=Quote.Status.PENDING).count(),
        "quote_approved_count": Quote.objects.filter(status=Quote.Status.APPROVED).count(),
        "construction_project_count": ConstructionProject.objects.count(),
    }

    return render(request, "admin_dashboard/dashboard.html", context)
