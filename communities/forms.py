from django import forms
from .models import Community
#from django.contrib.auth import get_user_model

#User = get_user_model()


class CommunityForm(forms.ModelForm):
    class Meta:
        model = Community
        fields = ['name', 'description', 'category', 'is_private']
        labels = {
            'name': 'Community name',
            'description': 'About this community',
            'category': 'Hobby category',
            'is_private': 'Private community',
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter a community name'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe your community...'
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')

        if len(name.strip()) < 3:
            raise forms.ValidationError(
                'Community name must contain at least 3 characters.'
            )

        return name


class CommunityJoinForm(forms.Form):
    confirm = forms.BooleanField(
        required=True,
        label='I agree to join this community.'
    )