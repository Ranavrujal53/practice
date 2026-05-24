from django.db import models

# Create your models here.
class Emp(models.Model):
    name = models.CharField(max_length=20)
    email = models.CharField(max_length=20)
    age = models.IntegerField()
    dept = models.CharField(max_length=20)
    image = models.ImageField(upload_to='images/',null=True)

    def __str__(self):
        return self.name