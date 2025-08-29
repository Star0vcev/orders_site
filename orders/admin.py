from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "title", "status", "created_at", "ready_at", "volume_type", "quantity")
    list_filter = ("status", "volume_type", "created_at")
    list_editable = ("status",)
    search_fields = ("title", "user__username", "user__first_name", "user__last_name")
    autocomplete_fields = ("user",)
    fields = ("user", "title", "volume_type", "description", "document", "quantity", "status", "ready_at")
    readonly_fields = ("ready_at",)


admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.model._meta.verbose_name = "Пользователь"
        self.model._meta.verbose_name_plural = "Пользователи"


@admin.register(Group)
class CustomGroupAdmin(GroupAdmin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.model._meta.verbose_name = "Группа"
        self.model._meta.verbose_name_plural = "Группы"
