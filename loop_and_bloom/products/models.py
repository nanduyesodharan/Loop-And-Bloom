from django.db import models

import uuid

from django.db.models import Sum

# Create your models here.

class BaseClass(models.Model):

     uuid=models.UUIDField(default=uuid.uuid4, unique=True)

     active_status=models.BooleanField(default=True)

     created_at=models.DateTimeField(auto_now=True)

     updated_at=models.DateTimeField(auto_now_add=True)

     class Meta:
         
         abstract=True

# class CategoryChoices(models.TextChoices):

#     POTTED_COLLECTION='Potted Collection','Potted Collection'

#     BOUQUET_COLLECTION='Bouquet Collection','Bouquet Collection'

class Category(BaseClass):

    name=models.CharField(max_length=30)

    class Meta:

        verbose_name='Categories'

        verbose_name_plural='Categories'

    def __str__(self):

        return self.name

# class FlowerTypeChoices(models.TextChoices):

#     SUNFLOWER = 'Sunflower','Sunflower'

#     LILY = 'Lily','Lily'

class FlowerType(BaseClass):

    name=models.CharField(max_length=30)

    class Meta:

        verbose_name='Flower Types'

        verbose_name_plural='Flower Types'

    def __str__(self):
        
        return self.name

# class ColorChoices(models.TextChoices):

#     RED = 'Red','Red'

#     WHITE = 'White','White'

#     PURPLE = 'Purple','Purple'

#     YELLOW = 'Yellow','Yellow'

class Color(BaseClass):

    name=models.CharField(max_length=30)

    class Meta:

        verbose_name='Colors'

        verbose_name_plural='Colors'

    def __str__(self):
        
        return self.name
    
class Flower(BaseClass):

    name = models.CharField(max_length=30)

    description = models.TextField()

    photo = models.ImageField(upload_to='flower-images')

    category = models.ForeignKey('Category',on_delete=models.CASCADE,related_name='flowers')

    flower_type = models.ForeignKey('FlowerType',on_delete=models.CASCADE)

    color = models.ForeignKey('Color',on_delete=models.CASCADE)

    is_available = models.BooleanField(default=True)

    price = models.FloatField()

    class Meta:

        verbose_name='Flowers'

        verbose_name_plural='Flowers'

    def __str__(self):

        return self.name

class WishList(BaseClass):

    user = models.OneToOneField('authentication.Profile',on_delete=models.CASCADE)

    flowers = models.ManyToManyField('Flower',blank=True)

    class Meta:
    
            verbose_name='Wishlists'
    
            verbose_name_plural='Wishlists'
    
    def __str__(self):

        return f'{self.user.username} WishList'
    
class Cart(BaseClass):

    user = models.OneToOneField('authentication.Profile',on_delete=models.CASCADE)

    flowers = models.ManyToManyField('Flower',blank=True)

    @property
    def get_total(self):

        total = self.flowers.aggregate(total=Sum('price')).get('total')

        return total if total else 0

    class Meta:

        verbose_name='Carts'

        verbose_name_plural='Carts'
    
    def __str__(self):

        return f'{self.user.username} Cart'

class PaymentOptionChoices(models.TextChoices):

    COD = 'COD','COD'

    ONLINE = 'Online','Online'

class DeliveryAddress(BaseClass):

    user = models.ForeignKey('authentication.Profile',on_delete=models.CASCADE)

    house_num_or_building_name = models.CharField(max_length=20)

    landmark = models.CharField(max_length=20)

    place = models.CharField(max_length=20)

    pincode = models.CharField(max_length=6)

    class Meta:

        verbose_name='Delivery Addresses'

        verbose_name_plural='Delivery Addresses'
    
    def __str__(self):

        return f'{self.user.username} Addresses'

class OrderStatusChoices(models.TextChoices):

    PLACED = 'Placed', 'Placed'

    PROCESSING = 'Processing', 'Processing'

    SHIPPED = 'Shipped', 'Shipped'

    DELIVERED = 'Delivered', 'Delivered'

    CANCELLED = 'Cancelled', 'Cancelled'

class Order(BaseClass):

    user = models.ForeignKey('authentication.Profile',on_delete=models.CASCADE)

    order_id = models.CharField(max_length=10)

    flowers = models.ManyToManyField('Flower')

    total_price = models.FloatField()

    payment_option = models.CharField(max_length=10,choices=PaymentOptionChoices.choices,null=True,blank=True)

    delivery_address = models.ForeignKey('DeliveryAddress',on_delete=models.SET_NULL,null=True,blank=True)

    status = models.CharField(max_length=20,choices=OrderStatusChoices.choices,default=OrderStatusChoices.PLACED)

    order_placed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    delivered_at = models.DateTimeField(null=True, blank=True)

    delivery_partner_name = models.CharField(max_length=100,null=True,blank=True)

    tracking_id = models.CharField(max_length=100,null=True,blank=True)

    shipped_at = models.DateTimeField(null=True,blank=True)

    class Meta:
    
            verbose_name='Orders'
    
            verbose_name_plural='Orders'
        
    def __str__(self):

        return f'{self.user.username} {self.order_id}'