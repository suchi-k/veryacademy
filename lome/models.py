from django.db import models

# Create your models here.

class Brand(models.Model):
   brand_id = models.BigAutoField(primary_key=True)
   name = models.CharField(max_length=100, unique=True)
   nickname = models.CharField(max_length=100, null=True, blank=True)

   def __str__(self):
      return self.name

   
class Category(models.Model):
   name = models.CharField(max_length=100)
   
   class Meta:
      db_table = 'categories'
      verbose_name_plural = "categories"

   def __str__(self):
      return self.name

class Product(models.Model):
   name = models.CharField("Product_Name", max_length=100, default='no-name',help_text= 'This field help text') 
   age = models.IntegerField()
   is_active = models.BooleanField(default=True)
   category = models.ForeignKey(Category, on_delete=models.PROTECT)
   category = models.ManyToManyField(Category)

   class Meta:
       ordering = ["age"]
       db_table = 'suchi_products'
   
   def __str__(self):
      return f"product_name: {self.name}, Age: {self.age}"

class Stock(models.Model):
   units = models.BigIntegerField()
   product = models.OneToOneField(Product, on_delete=models.CASCADE)

   class Meta:
       db_table = 'stocks'
       