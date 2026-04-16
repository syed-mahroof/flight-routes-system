from django.db import models

# Create your models here.

class Airport(models.Model):
    POSITION_CHOICES = (
        ('L', 'Left'),
        ('R', 'Right'),
    )

    code = models.CharField(max_length=2, unique=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children'
    )
    position = models.CharField(max_length=1, choices=POSITION_CHOICES)
    distance = models.IntegerField()  # distance from parent

    def __str__(self):
        return self.code