
from django.db import models
from django.contrib.auth.models import User


# 1. Resource Monitoring
class ResourceRecord(models.Model):

    RESOURCE_CHOICES = [
        ('Electricity', 'Electricity'),
        ('Water', 'Water'),
        ('Waste', 'Waste'),
        ('Materials', 'Materials'),
    ]

    resource_type = models.CharField(
        max_length=30,
        choices=RESOURCE_CHOICES
    )

    quantity = models.FloatField()
    unit = models.CharField(max_length=20)
    location = models.CharField(max_length=100)

    recorded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.resource_type


# 2. Wastage Reports

# 2. Wastage Reports
class WastageReport(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    resource_type = models.CharField(max_length=30)
    location = models.CharField(max_length=100)
    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.resource_type

# 3. Student Innovation Ideas


class InnovationIdea(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50)
    description = models.TextField()

    status = models.CharField(
        max_length=30,
        default='Submitted'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title
