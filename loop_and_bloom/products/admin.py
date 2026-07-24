from django.contrib import admin

from . import models

# Register your models here.

admin.site.register(models.Flower)

admin.site.register(models.Category)

admin.site.register(models.FlowerType)

admin.site.register(models.Color)