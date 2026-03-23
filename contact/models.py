from django.db import models


class ContactMessage(models.Model):
    """Stores every message submitted through the portfolio contact form."""

    STATUS_CHOICES = [
        ('new',      'New'),
        ('read',     'Read'),
        ('replied',  'Replied'),
        ('archived', 'Archived'),
    ]

    name       = models.CharField(max_length=120)
    email      = models.EmailField()
    subject    = models.CharField(max_length=200, blank=True)
    message    = models.TextField()
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    read_at    = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name        = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"[{self.status.upper()}] {self.name} — {self.subject or 'No subject'} ({self.created_at:%d %b %Y})"
