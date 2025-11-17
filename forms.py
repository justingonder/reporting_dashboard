from django import forms
from .models import ReportingDashboardSettings

class ReportingDashboardSettingsForm(forms.ModelForm):
    class Meta:
        model = ReportingDashboardSettings
        fields = '__all__'
        widgets = {
            'ontime_color': forms.TextInput(attrs={'type': 'color'}),
            'stale_color': forms.TextInput(attrs={'type': 'color'}),
            'very_stale_color': forms.TextInput(attrs={'type': 'color'}),
        }
