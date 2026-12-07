from django.shortcuts import render
from django.views.generic import CreateView
from .forms import CustomUserCreationForm

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import UpdateView
from django.urls import reverse_lazy
from .models import Profile
from .forms import ProfileForm

from django.contrib.auth.models import Group


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = 'accounts/profile_form.html'

    def get_object(self, queryset=None):
        profile, created = Profile.objects.get_or_create(
            user=self.request.user
        )
        return profile

    def get_success_url(self):
        return self.request.path


class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        members_group, created = Group.objects.get_or_create(
            name='Community Members'
        )
        self.object.groups.add(members_group)
        Profile.objects.create(user=self.object)
        return response
