from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    bio = models.TextField()
    is_public = models.BooleanField(default=True)

    def __str__(self):
        return self.name