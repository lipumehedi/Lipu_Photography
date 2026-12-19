from django import forms

from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'contact', 'package', 'date', 'place', 'message']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }