from django.db import models
from django.core.exceptions import ValidationError

class TravelProject(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    def update_completed_status(self):
        if self.places.exists() and not self.places.filter(visited=False).exists():
            self.completed = True
            self.save()


class ProjectPlace(models.Model):
    project = models.ForeignKey(
        TravelProject,
        related_name='places',
        on_delete=models.CASCADE
    )
    external_id = models.CharField(max_length=100)
    title = models.CharField(max_length=255)
    notes = models.TextField(blank=True)
    visited = models.BooleanField(default=False)

    class Meta:
        unique_together = ('project', 'external_id')

    def clean(self):
        if not self.project_id:
            return

        if self.project.places.count() >= 10:
            raise ValidationError("Maximum 10 places per project allowed")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
        if self.project_id:
            self.project.update_completed_status()

