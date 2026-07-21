"""Model for Comments"""

from django.db import models
from django.conf import settings

from .user import User
from .game import Game

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='comments')
    title = models.CharField(max_length=255)
    comment_body = models.TextField()
    is_spoiler = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_removed = models.BooleanField(default=False)
    removed_at = models.DateTimeField(null=True, blank=True)
    removed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True,
        on_delete=models.SET_NULL, related_name="removed_comments"
    )

    def __str__(self):
        return f"{self.user} - {self.title}"
