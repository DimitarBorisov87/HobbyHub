from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView, DeleteView
from .forms import CommunityForm

from .models import Community
from django.views.decorators.http import require_POST
from django.contrib.auth.mixins import UserPassesTestMixin

from django.db import models
from django.http import HttpResponseForbidden


class CommunityListView(ListView):
    model = Community
    template_name = 'communities/community_list.html'
    context_object_name = 'communities'

    def get_queryset(self):
        queryset = Community.objects.prefetch_related('members')

        if self.request.user.is_authenticated:
            return queryset.filter(
                models.Q(is_private=False) |
                models.Q(members=self.request.user) |
                models.Q(creator=self.request.user)
            ).distinct()

        return queryset.filter(is_private=False)


class CommunityCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Community
    form_class = CommunityForm
    template_name = 'communities/community_form.html'
    success_url = reverse_lazy('communities:community_list')

    def form_valid(self, form):
        form.instance.creator = self.request.user
        return super().form_valid(form)

    def test_func(self):
        return self.request.user.groups.filter(
            name='Community Moderators'
        ).exists()


class CommunityUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Community
    form_class = CommunityForm
    template_name = 'communities/community_form.html'

    def test_func(self):
        community = self.get_object()
        return community.creator == self.request.user

    def get_success_url(self):
        return reverse_lazy('communities:community_list')


class CommunityDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Community
    template_name = 'communities/community_confirm_delete.html'
    success_url = reverse_lazy('communities:community_list')

    def test_func(self):
        community = self.get_object()
        return community.creator == self.request.user


@login_required
@require_POST
def join_community(request, pk):
    community = get_object_or_404(Community, pk=pk)
    if community.is_private and request.user != community.creator and not community.members.filter(
            pk=request.user.pk).exists():
        return HttpResponseForbidden("You cannot join a private community.")
    community.members.add(request.user)
    return redirect('communities:community_list')
