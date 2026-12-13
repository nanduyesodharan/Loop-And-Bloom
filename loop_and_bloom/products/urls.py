
from django.urls import path

from . import views

urlpatterns=[

    path('',views.HomeView.as_view(),name='home'),

    path('add-product/',views.AddProductView.as_view(),name='add-product'),

    path('flower-details/<str:uuid>/',views.FlowerDetailsView.as_view(),name='flower-details'),

    path('flower-edit/<str:uuid>/',views.FlowerEditView.as_view(),name='flower-edit'),

    path('flower-delete/<str:uuid>/',views.FlowerDeleteView.as_view(),name='flower-delete'),

    path('deleted-flowers/',views.DeletedFlowersView.as_view(),name='deleted-flowers'),

    path('restore-flower/<uuid:uuid>/',views.RestoreFlowerView.as_view(),name='restore-flower'),

    path('address-list/',views.DeliveryAddressListView.as_view(),name='address-list'),

    path('add-address/', views.AddDeliveryAddressView.as_view(), name='add-address'),

    path('edit-address/<str:uuid>/',views.UpdateDeliveryAddressView.as_view(),name='edit-address'),

    path('delete-address/<str:uuid>/',views.DeleteDeliveryAddressView.as_view(),name='delete-address'),

    path('add-wishlist/<str:uuid>/',views.AddToWishList.as_view(),name='add-wishlist'),

    path('remove-wishlist/<str:uuid>/',views.RemoveFromWishList.as_view(),name='remove-wishlist'),

    path('wishlist/',views.WishListView.as_view(),name='wishlist'),

    path('add-cart/<str:uuid>/',views.AddToCart.as_view(),name='add-cart'),

    path('remove-cart/<str:uuid>/',views.RemoveFromCart.as_view(),name='remove-cart'),

    path('checkout/',views.CheckoutView.as_view(),name='checkout'),

    path('place-order/<str:uuid>/',views.PlaceOrderView.as_view(),name='place-order'),

    path('orders/',views.OrderView.as_view(),name='orders'),

    path('admin-order/',views.AdminOrderView.as_view(),name='admin-order'),

    path('admin-order-lookup/',views.AdminOrderLookupView.as_view(),name='admin-order-lookup'),

    path('cancel-order/<str:order_id>/',views.CancelOrderView.as_view(),name='cancel-order'),

    path('orders/<str:order_id>/',views.OrderDetailView.as_view(),name='order-detail'),

    path('categories/', views.CategoryListView.as_view(), name='categories'),
    
    path('add-category/', views.CategoryCreateView.as_view(), name='add-category'),
    
    path('edit-category/<str:uuid>/', views.CategoryEditView.as_view(), name='edit-category'),
    
    path('delete-category/<str:uuid>/', views.CategoryDeleteView.as_view(), name='delete-category'),
]