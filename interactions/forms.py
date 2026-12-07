from django import forms
from .models import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        labels = {
            'content': 'Your comment',
        }

        widgets = {
            'content': forms.Textarea(attrs={
                'placeholder': 'Write your comment here...'
            }),
        }

    def clean_content(self):
        content = self.cleaned_data.get('content')

        if len(content.strip()) < 2:
            raise forms.ValidationError(
                'Comment must contain at least 2 characters.'
            )

        return content