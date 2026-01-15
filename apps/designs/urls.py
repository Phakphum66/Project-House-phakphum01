from django.urls import path

from .views import (
    HouseDesignRequestCreateView,
    HouseDesignRequestDeleteView,
    HouseDesignRequestDetailView,
    HouseDesignRequestListView,
    HouseDesignRequestUpdateView,
)

app_name = "designs"

urlpatterns = [
    path("", HouseDesignRequestListView.as_view(), name="design_request_list"),
    path("add/", HouseDesignRequestCreateView.as_view(), name="design_request_add"),
    path("<int:pk>/", HouseDesignRequestDetailView.as_view(), name="design_request_detail"),
    path("<int:pk>/edit/", HouseDesignRequestUpdateView.as_view(), name="design_request_edit"),
    path("<int:pk>/delete/", HouseDesignRequestDeleteView.as_view(), name="design_request_delete"),
]
