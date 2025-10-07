from django.db import models

# Create your models here.

class Students(models.Model):
    first_name = models.CharField(max_length=50)
    last_name =  models.CharField(max_length=50)
    age = models.IntegerField()
    roll_no = models.IntegerField()
    
    class meta:
        ordering = ['first_name']
        db_table = 'Student_details'
    
    def __str__(self):
        return self.first_name