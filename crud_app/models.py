from django.db import models

# Create your models here.

class CRUD(models.Model):
    Name = models.CharField(max_length=250)
    Age = models.IntegerField()
    Phone = models.CharField(max_length=10)
    Location = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.Name
