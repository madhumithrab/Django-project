from django.conf import settings
from django.db import models

# Create your models here.

class Follow(models.Model):
    follower = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="following", on_delete=models.CASCADE)
    following = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="followers", on_delete=models.CASCADE)

    class Meta:
        unique_together = ('follower', 'following')