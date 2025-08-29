from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from .models import Order, OrderStatus
from .forms import OrderForm

class SignInView(LoginView):
    template_name = "auth/login.html"

class SignOutView(LogoutView):
    pass

class StaffOrOwnerQuerysetMixin(LoginRequiredMixin):
    def get_queryset(self):
        qs = Order.objects.all()
        if not self.request.user.is_staff:
            qs = qs.filter(user=self.request.user)
        status = self.request.GET.get("status")
        if status in dict(OrderStatus.choices):
            qs = qs.filter(status=status)
        return qs

class OrderListView(StaffOrOwnerQuerysetMixin, ListView):
    template_name = "orders/order_list.html"
    context_object_name = "orders"
    paginate_by = 20

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["statuses"] = OrderStatus
        ctx["selected_status"] = self.request.GET.get("status") or ""
        return ctx

class OrderDetailView(StaffOrOwnerQuerysetMixin, DetailView):
    template_name = "orders/order_detail.html"
    context_object_name = "order"

class OrderCreateView(LoginRequiredMixin, CreateView):
    template_name = "orders/order_form.html"
    form_class = OrderForm
    success_url = reverse_lazy("orders:list")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs.setdefault("initial", {})["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
