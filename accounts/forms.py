from django import forms
from .models import Profile
from django.contrib.auth.forms import UserCreationForm
from .models import User


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'location', 'image']
        labels = {
            'bio': 'About me',
            'location': 'My location',
            'image': 'Profile picture',
        }

        help_texts = {
            'bio': 'Tell the community a little about yourself (at least 10 characters).',
            'location': 'Enter your city or region.',
        }

    def clean_bio(self):
        bio = self.cleaned_data.get('bio')

        if bio and len(bio.strip()) < 10:
            raise forms.ValidationError(
                'Biography must contain at least 10 characters.'
            )

        return bio


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']

