from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=200)
    skills_required = models.TextField(help_text="Comma separated skills")
    location = models.CharField(max_length=100)
    experience = models.IntegerField(default=0, help_text="Years of experience required")
    salary = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title