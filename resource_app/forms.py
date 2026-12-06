
from django import forms
from .models import ResourceRecord, InnovationIdea, WastageReport


class ResourceRecordForm(forms.ModelForm):
    class Meta:
        model = ResourceRecord
        fields = ['resource_type', 'quantity', 'unit', 'location']


class InnovationIdeaForm(forms.ModelForm):
    class Meta:
        model = InnovationIdea
        fields = ['title', 'category', 'description']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter your innovative idea title'
            }),
            'category': forms.TextInput(attrs={
                'placeholder': 'Example: Water, Electricity, Waste'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe your innovative idea...',
                'rows': 5
            }),
        }


class WastageReportForm(forms.ModelForm):
    class Meta:
        model = WastageReport
        fields = ['resource_type', 'location', 'description']

        widgets = {
            'resource_type': forms.TextInput(attrs={
                'placeholder': 'Example: Water, Electricity, Waste'
            }),
            'location': forms.TextInput(attrs={
                'placeholder': 'Enter the location'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the wastage problem...',
                'rows': 5
            }),
        }
