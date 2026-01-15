"""URL configuration.

Apps will be wired in later steps.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path("", TemplateView.as_view(template_name="home.html"), name="home"),
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("catalog/", include("apps.catalog.urls")),
    path("designs/", include("apps.designs.urls")),
    path("quotes/", include("apps.quotes.urls")),
    path("construction/", include("apps.construction.urls")),
    path("chat/", include("apps.chat.urls")),
    path("dashboard/", include("apps.admin_dashboard.urls")),
]

# Dev-only serving of user uploads
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
