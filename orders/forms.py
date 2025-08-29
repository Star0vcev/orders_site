from django import forms
from .models import Order, VolumeType

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ("title", "volume_type", "description", "document", "quantity")
        widgets = {
            "volume_type": forms.Select(attrs={"hx-get": "", "hx-target": "#volume-fields"}),
        }

    def clean(self):
        cleaned = super().clean()
        instance = Order(**{**cleaned, "user": self.initial.get("user")})
        instance.full_clean()
        return cleaned
