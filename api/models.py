from django.db import models


class Ticket(models.Model):
    """One processed ticket. Escalations are just tickets with resolution='escalated'."""

    ticket_id = models.CharField(max_length=32, unique=True)
    sender = models.EmailField()
    subject = models.CharField(max_length=300)
    body = models.TextField()
    category = models.CharField(max_length=20, blank=True)
    urgency = models.CharField(max_length=10, blank=True)
    confidence = models.FloatField(null=True, blank=True)
    resolution = models.CharField(max_length=20, blank=True)  # auto_replied | escalated
    reply = models.TextField(blank=True)
    escalation_summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.ticket_id} [{self.resolution}] {self.subject}"
