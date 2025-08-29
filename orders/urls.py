from django.urls import path
from .views import (
    SignInView, SignOutView,
    OrderListView, OrderDetailView, OrderCreateView
)

app_name = "orders"

urlpatterns = [
    path("login/", SignInView.as_view(), name="login"),
    path("logout/", SignOutView.as_view(), name="logout"),
    path("", OrderListView.as_view(), name="list"),
    path("new/", OrderCreateView.as_view(), name="create"),
    path("<int:pk>/", OrderDetailView.as_view(), name="detail"),
]
