from django.db import models

# Create your models here.
class Expenses(models.Model):
    title = models.CharField(max_length=100)
    amount = models.FloatField()
    category = models.CharField(max_length=150)
    date = models.DateField()

    def __str__(self):
        return self.expense

