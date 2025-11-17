from django.db import models

class ReportingDashboardSettings(models.Model):
    stale_unassigned_days = models.PositiveIntegerField(default=7, help_text="Days until an unassigned submission is considered 'stale'.")
    very_stale_unassigned_days = models.PositiveIntegerField(default=14, help_text="Days until an unassigned submission is considered 'very stale'.")

    stale_review_days = models.PositiveIntegerField(default=7, help_text="Days until a submission with completed reviews is considered 'stale'.")
    very_stale_review_days = models.PositiveIntegerField(default=14, help_text="Days until a submission with completed reviews is considered 'very stale'.")

    ontime_color = models.CharField(max_length=7, default='#00FF00')
    stale_color = models.CharField(max_length=7, default='#FFFF00')
    very_stale_color = models.CharField(max_length=7, default='#FF0000')

    def __str__(self):
        return "Reporting Dashboard Settings"
