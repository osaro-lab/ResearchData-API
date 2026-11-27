from django.db import models

class Dataset(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    source = models.CharField(max_length=160)
    record_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
