from django.conf import settings
from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError


class OrderStatus(models.TextChoices):
    CREATED = "created", "создан"
    PROCESSING = "processing", "обрабатывается"
    PICKING = "picking", "собирается"
    SHIPPING = "shipping", "доставляется"
    READY = "ready", "готов"

class VolumeType(models.TextChoices):
    SINGLE = "single", "единичный"
    MULTI = "multi", "множественный"

def order_document_path(instance, filename):
    return f"orders/{instance.user_id}/{instance.id or 'new'}/{filename}"

class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    title = models.CharField("наименование", max_length=255)

    volume_type = models.CharField("тип объёма", max_length=10, choices=VolumeType.choices)
    description = models.TextField("описание", blank=True)
    document = models.FileField("документ", upload_to=order_document_path, blank=True)
    quantity = models.PositiveIntegerField("количество", default=1)

    status = models.CharField("статус", max_length=20, choices=OrderStatus.choices, default=OrderStatus.CREATED)
    created_at = models.DateTimeField("дата создания", auto_now_add=True)
    ready_at = models.DateTimeField("дата готовности", null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def clean(self):
        if self.volume_type == VolumeType.SINGLE:

            if not self.description:
                raise ValidationError({"description": "Для единичного объёма укажите описание"})

            self.document = self.document or None
            self.quantity = 1

        elif self.volume_type == VolumeType.MULTI:

            if not self.document:
                raise ValidationError({"document": "Для множественного объёма прикрепите документ"})

            if not self.quantity or self.quantity < 1:
                raise ValidationError({"quantity": "Укажите положительное количество"})

    def save(self, *args, **kwargs):
        if self.status == OrderStatus.READY and self.ready_at is None:
            self.ready_at = timezone.now()
        if self.status != OrderStatus.READY and self.ready_at is not None:
            self.ready_at = None
        super().save(*args, **kwargs)

    def __str__(self):
        return f"#{self.pk} {self.title}"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"