from django.urls import path

from .views import ConstructionProjectDetailView, ConstructionProjectListView, ProgressUpdateCreateView

app_name = "construction"

urlpatterns = [
    path("", ConstructionProjectListView.as_view(), name="project_list"),
    path("<int:pk>/", ConstructionProjectDetailView.as_view(), name="project_detail"),
    path("<int:project_id>/progress/add/", ProgressUpdateCreateView.as_view(), name="progress_add"),
]
