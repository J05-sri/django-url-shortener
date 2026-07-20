from django.db import models
import secrets

class ShortURL(models.Model):
    original_url = models.URLField(max_length=1000)
    short_code = models.CharField(max_length=10, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    clicks_count = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        # Base implementation: If no short code exists, generate an alphanumeric string
        if not self.short_code:
            while True:
                # Generates a random, secure 6-character token (e.g., 'a8f3b2')
                new_code = secrets.token_urlsafe(6)[:6]
                # Check for absolute collision safety inside the DB
                if not ShortURL.objects.filter(short_code=new_code).exists():
                    self.short_code = new_code
                    break
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.short_code} -> {self.original_url}"