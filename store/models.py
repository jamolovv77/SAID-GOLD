from django.db import models
from django.urls import reverse
class Category(models.Model):
    name=models.CharField('Номи категория',max_length=80); slug=models.SlugField('Рамзи URL',unique=True); image=models.ImageField('Акси категория',upload_to='categories/',blank=True,help_text='Аксеро интихоб кун; он дар кортҳои категория нишон дода мешавад.')
    class Meta: verbose_name='категория'; verbose_name_plural='Категорияҳо'
    def __str__(self): return self.name
class Product(models.Model):
    GOLD_CHOICES=[('yellow','Yellow Gold'),('white','White Gold'),('rose','Rose Gold'),('mixed','Mixed Gold')]
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products'); name=models.CharField(max_length=160); slug=models.SlugField(unique=True); code=models.CharField(max_length=40,unique=True); description=models.TextField(); price=models.DecimalField(max_digits=12,decimal_places=2); discount_price=models.DecimalField(max_digits=12,decimal_places=2,blank=True,null=True); image=models.ImageField(upload_to='products/',blank=True); purity=models.PositiveIntegerField(default=585); weight=models.DecimalField(max_digits=7,decimal_places=2,default=1); gold_color=models.CharField(max_length=20,choices=GOLD_CHOICES,default='yellow'); available=models.BooleanField(default=True); featured=models.BooleanField(default=False); created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-featured','-created_at']; indexes=[models.Index(fields=['category','price']),models.Index(fields=['purity','gold_color'])]
    def __str__(self): return self.name
    def get_absolute_url(self): return reverse('product_detail',args=[self.slug])
    @property
    def current_price(self): return self.discount_price or self.price
class ProductImage(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='images'); image=models.ImageField(upload_to='products/gallery/')
class Order(models.Model):
    STATUS=[('new','New'),('pending','Pending'),('confirmed','Confirmed'),('processing','Processing'),('shipped','Shipped'),('completed','Completed'),('cancelled','Cancelled')]
    number=models.CharField(max_length=20,unique=True); full_name=models.CharField(max_length=120); phone=models.CharField(max_length=40); address=models.TextField(); message=models.TextField(blank=True); status=models.CharField(max_length=20,choices=STATUS,default='new'); total=models.DecimalField(max_digits=12,decimal_places=2); created_at=models.DateTimeField(auto_now_add=True)
class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items'); product=models.ForeignKey(Product,on_delete=models.PROTECT); quantity=models.PositiveIntegerField(); price=models.DecimalField(max_digits=12,decimal_places=2)
