from django.db import models
from django.utils import timezone
import random

# Event model
class Event(models.Model):
    name = models.CharField(max_length=200)
    img = models.ImageField(upload_to='static/images/')
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    category = models.ForeignKey('Category', on_delete=models.CASCADE, related_name='events')

    def __str__(self):
        return self.name

# Participant model
class Participant(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField( editable=False, unique=True)
    events = models.ManyToManyField(Event, related_name='participants')

    def __str__(self):
        return self.name

# Category model
class Category(models.Model):
    name = models.CharField(max_length=200 ,unique=True )
    description = models.TextField()

    def __str__(self):
        return self.name
