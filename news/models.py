from django.db import models


class SearchHistory(models.Model):
    url = models.URLField()
    keywords = models.TextField()
    results = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.url} | {self.created_at}"