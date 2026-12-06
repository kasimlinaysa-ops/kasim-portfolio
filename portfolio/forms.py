from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """Validated contact form for Linaysa P. Kasim's portfolio."""

    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'subject', 'message']
        labels = {
            'full_name': 'Full Name',
            'email': 'Email Address',
            'subject': 'Subject',
            'message': 'Message',
        }
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Your full name',
                'autocomplete': 'name',
                'class': 'form-input',
                'required': True,
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'you@example.com',
                'autocomplete': 'email',
                'class': 'form-input',
                'required': True,
            }),
            'subject': forms.TextInput(attrs={
                'placeholder': 'What would you like to talk about?',
                'class': 'form-input',
                'required': True,
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Write your message here...',
                'rows': 5,
                'class': 'form-input form-textarea',
                'required': True,
            }),
        }

    def clean_full_name(self):
        value = self.cleaned_data.get('full_name', '').strip()
        if len(value) < 2:
            raise forms.ValidationError('Please enter your full name (at least 2 characters).')
        return value

    def clean_email(self):
        return self.cleaned_data.get('email', '').strip().lower()

    def clean_subject(self):
        value = self.cleaned_data.get('subject', '').strip()
        if len(value) < 3:
            raise forms.ValidationError('Please enter a subject (at least 3 characters).')
        return value

    def clean_message(self):
        value = self.cleaned_data.get('message', '').strip()
        if len(value) < 10:
            raise forms.ValidationError('Please write a message of at least 10 characters.')
        return value
