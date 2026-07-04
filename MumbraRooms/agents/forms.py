from django import forms
from django.core.exceptions import ValidationError

from agents.models import AgentProfile


class AgentProfileForm(forms.ModelForm):
    email = forms.EmailField(required=False)

    class Meta:
        model = AgentProfile
        fields = [
            "profile_photo",
            "full_name",
            "email",
            "phone",
            "whatsapp",
            "agency_name",
            "about",
            "experience",
        ]

    widgets = {
        "profile_photo": forms.ClearableFileInput(attrs={"accept": "image/*"}),
        "about": forms.Textarea(attrs={"rows": 4}),
    }


    def clean_profile_photo(self):
        f = self.cleaned_data.get("profile_photo")
        if not f:
            return f

        max_mb = 5
        if f.size > max_mb * 1024 * 1024:
            raise ValidationError(f"Maximum image size is {max_mb} MB")

        # Accept only JPG/JPEG/PNG
        name = f.name.lower()
        if not (name.endswith('.jpg') or name.endswith('.jpeg') or name.endswith('.png')):
            raise ValidationError("Only JPG, JPEG, or PNG images are allowed.")

        return f

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['email'].initial = self.instance.email

    def save(self, commit=True):
        # Make sure we persist email changes on the related User.
        instance = super().save(commit=False)

        # Persist email changes on the related User.
        if 'email' in self.cleaned_data:
            instance.email = self.cleaned_data['email']

        if commit:
            instance.save()
        return instance





