
from django.urls import path

from . import views

urlpatterns=[

    path('',views.HomeView.as_view(),name='home'),

    path('add-product/',views.AddProductView.as_view(),name='add-product'),

    path('flower-details/<str:uuid>/',views.FlowerDetailsView.as_view(),name='flower-details'),

    path('flower-edit/<str:uuid>/',views.FlowerEditView.as_view(),name='flower-edit'),

    path('flower-delete/<str:uuid>/',views.FlowerDeleteView.as_view(),name='flower-delete'),
]