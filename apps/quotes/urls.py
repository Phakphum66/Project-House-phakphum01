from django.urls import path

from .views import QuoteApproveView, QuoteCreateView, QuoteDetailView, QuoteListView

app_name = "quotes"

urlpatterns = [
    path("", QuoteListView.as_view(), name="quote_list"),
    path("add/", QuoteCreateView.as_view(), name="quote_add"),
    path("<int:pk>/", QuoteDetailView.as_view(), name="quote_detail"),
    path("<int:pk>/approve/", QuoteApproveView.as_view(), name="quote_approve"),
]
