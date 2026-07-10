"""model for users"""

from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    profile_image = models.URLField(blank=True, null=False, default="/default-avatar.png")
    is_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    about_me = models.TextField(blank=True, null=True)
    favorite_game = models.ForeignKey(
        'Game', on_delete=models.SET_NULL, null=True, blank=True, related_name='favorited_by'
    )
    wants_to_play_next = models.ForeignKey(
        'Game', on_delete=models.SET_NULL, null=True, blank=True, related_name='wishlisted_by'
    )

    def __str__(self):
        return self.username