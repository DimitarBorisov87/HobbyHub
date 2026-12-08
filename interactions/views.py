from django.shortcuts import render

from notifications.tasks import create_notification
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .models import Comment
from .forms import CommentForm

from events.models import Event
from django.shortcuts import get_object_or_404
from django.urls import reverse

from django.views.generic import DeleteView
from django.contrib.auth.mixins import UserPassesTestMixin


class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'interactions/comment_form.html'

    def get_success_url(self):
        return reverse(
            'events:event_detail',
            kwargs={'pk': self.kwargs['event_pk']}
        )

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.instance.event = get_object_or_404(
            Event,
            pk=self.kwargs['event_pk']
        )
        return form

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.event = get_object_or_404(
            Event,
            pk=self.kwargs['event_pk']
        )

        response = super().form_valid(form)

        event = self.object.event
        if event.organizer != self.request.user:
            try:
                create_notification.delay(
                    event.organizer_id,
                    f'{self.request.user.username} commented on your event: {event.title}'
                )
            except Exception:
                create_notification(
                    event.organizer_id,
                    f'{self.request.user.username} commented on your event: {event.title}'
                )

        return response


class CommentDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Comment
    template_name = 'interactions/comment_confirm_delete.html'

    def test_func(self):
        comment = self.get_object()
        return comment.author == self.request.user

    def get_success_url(self):
        return reverse(
            'events:event_detail',
            kwargs={'pk': self.object.event.pk}
        )
