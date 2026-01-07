from django.db import models

class Expense(models.Model):
    amount = models.IntegerField()
    description = models.CharField(max_length=200)
    date = models.DateField()

    def __str__(self):
        return self.description