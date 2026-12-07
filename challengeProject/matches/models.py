from django.db import models
from django.contrib.auth.models import User


class Match(models.Model):
    host = models.ForeignKey(User, on_delete=models.CASCADE)
    players = models.ManyToManyField(
        User, 
        related_name='matches',
        blank=True
    )
    game = models.CharField(max_length=30)
    end = models.DateTimeField()

class Challenge(models.Model):
    game = models.CharField(max_length=30)
    desc = models.TextField()
    points = models.PositiveIntegerField()


