from itertools import product
from pyclbr import Class
from turtle import title
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.forms import BooleanField, CharField
from django.urls import reverse
from django.utils.text import slugify
from django.contrib.auth import get_user_model


class ProductCategory(models.Model):
    title = models.CharField(max_length = 300 , db_index=True , verbose_name="عنوان")
    url_title = models.CharField(max_length = 300 , db_index=True  , verbose_name="عنوان در url")
    is_active =models.BooleanField(verbose_name="فعال / غیر فعال")
    is_delete = models.BooleanField(verbose_name="حذف شده / نشده")
    
    def __str__(self):
        return f"{self.title} - {self.url_title}"
    
    class Meta:
        verbose_name = 'دسته بندی'
        verbose_name_plural = 'دسته بندی ها'




class Product(models.Model):
    title = models.CharField(max_length = 300 )
    img = models.ImageField(upload_to='img/'  , null= True , blank=True)
    category = models.ForeignKey(ProductCategory,on_delete=models.CASCADE  , verbose_name= "دسته بندی ها " , related_name="product_categories" , blank=True , null=True)
    price = models.IntegerField(verbose_name="قیمت")
    stock = models.IntegerField(default=1)
    short_description = models.CharField(verbose_name="توضیحات کوتاه" ,  max_length=360 , db_index=True , null=True )
    description = models.TextField(verbose_name="توضیحات اصلی"   ,db_index=True  )
    slug = models.SlugField(max_length = 300 , default="" , db_index=True , blank=True , unique=True)
    is_delete = models.BooleanField(verbose_name="حذف شده / نشده")
    is_active = models.BooleanField(verbose_name="فعال / غیرفعال" , default=False)
    
    def get_absolute_url(self):
        return reverse("detail", args=[ self.slug])
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super().save(*args, **kwargs) 
    
    def __str__(self):
        return f"{self.title} - {self.price}"

    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'



class Order(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)  # هر سفارش به یک کاربر تعلق دارد
    created_at = models.DateTimeField(auto_now_add=True)      # تاریخ ایجاد سفارش
    is_paid = models.BooleanField(default=False)              

    def __str__(self):
        return f"سفارش شماره {self.id} برای {self.user.username}"

    def total_price(self):
        total = 0
        for item in self.items.all():  # تمام آیتم‌های سفارش
            total += item.cost()       # هزینه هر آیتم را به جمع اضافه کن
        return total


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')  # آیتم به سفارش مرتبط است 
    product = models.ForeignKey(Product, on_delete=models.PROTECT)                  # محصول این آیتم
    quantity = models.PositiveIntegerField(default=1)                                # تعداد محصول

    def __str__(self):
        return f"{self.quantity} عدد از {self.product.title}"


    def cost(self):
        return self.product.price * self.quantity  # قیمت کل این آیتم = قیمت محصول × تعداد