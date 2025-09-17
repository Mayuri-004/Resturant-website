from django.db import models

# # Create your models here.
class ItemList(models.Model):
    Chategory_name = models.CharField(max_length=100)
    
class Items(models.Model):
    Item_name = models.CharField(max_length=100)
    description=models.TextField(blank=False)
    Price=models.IntegerField()
    category=models.ForeignKey(ItemList,related_name='Name',on_delete=models.CASCADE)
    

class AboutUs(models.Model):
    Description=models.TextField(blank=False)

class BookTable(models.Model):
    Name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    total_persons = models.PositiveIntegerField()
    booking_date = models.DateField()
