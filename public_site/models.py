from django.db import models

# Create your models here.
from django.db import models


class SiteContent(models.Model):
    page_name = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=200)
    body = models.TextField()
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.page_name