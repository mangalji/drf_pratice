from django.db import models

class Item(models.Model):
    category = models.CharField(max_length=100)
    subcategory = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    amount = models.PositiveIntegerField()
    

    def __str__(self) -> str:
        return self.name
