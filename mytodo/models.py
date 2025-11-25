from django.db import models

# Create your models here.
class Vegetable(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    quantity = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    Product_image=models.ImageField(upload_to='products/',null=True, blank=True)
    def __str__(self):
        return self.name



class Loginpage(models.Model):
    name=models.CharField(max_length=50)
    phoneno=models.BigIntegerField()
    email=models.EmailField()
    def __str__(self):
        return self.name
    

class Signuppage(models.Model):
        name=models.CharField(max_length=50)
        email=models.EmailField()
        password=models.CharField(max_length=100)  
        confirmpassword=models.CharField(max_length=100)  

        def __str__(self):
             return self.name
    
    

