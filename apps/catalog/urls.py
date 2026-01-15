from django.urls import path

from .views import (
    HouseDesignCreateView,
    HouseDesignDeleteView,
    HouseDesignDetailView,
    HouseDesignListView,
    HouseDesignUpdateView,
)

app_name = "catalog"

urlpatterns = [
    path("designs/", HouseDesignListView.as_view(), name="house_design_list"),
    path("designs/<int:pk>/", HouseDesignDetailView.as_view(), name="house_design_detail"),
    path("designs/add/", HouseDesignCreateView.as_view(), name="house_design_add"),
    path("designs/<int:pk>/edit/", HouseDesignUpdateView.as_view(), name="house_design_edit"),
    path("designs/<int:pk>/delete/", HouseDesignDeleteView.as_view(), name="house_design_delete"),
]
