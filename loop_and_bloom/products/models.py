from django.db import models

import uuid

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

    category = models.ForeignKey('Category',on_delete=models.CASCADE)

    flower_type = models.ForeignKey('FlowerType',on_delete=models.CASCADE)

    color = models.ForeignKey('Color',on_delete=models.CASCADE)

    is_available = models.BooleanField(default=True)

    price = models.FloatField()

    class Meta:

        verbose_name='Flowers'

        verbose_name_plural='Flowers'

    def __str__(self):

        return self.name