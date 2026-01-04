from django.db import models

# Create your models here.
#Map your class attributes to table columns
class Client(models.Model): 
    
    client_name = models.CharField(max_length=200)
    GSTN_id = models.CharField(max_length=200)
    product_name = models.CharField(max_length=200)
    product_id = models.IntegerField()
    product_code = models.CharField(max_length=200)
    quantity = models.IntegerField()
    billing_address = models.CharField(max_length=200)
    shipping_address = models.CharField(max_length=200)
    client_phone = models.IntegerField()
    client_email=models.EmailField(max_length=200)
    payment_mode=models.CharField(max_length=200)
    price=models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True) #current date time added automatically
    updated_at = models.DateField(auto_now=True)
    #view given field in django admin panel 
    def __str__(self):
        # return "%s %s %s " %(self.s_name, self.s_fathername, self.s_email)
        return f"{self.GSTN_id},{self.client_email}"