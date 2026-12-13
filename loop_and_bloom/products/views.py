from django.shortcuts import render,redirect,get_object_or_404

from django.views import View

from .models import Flower,Category,WishList,Cart,Order,DeliveryAddress,OrderStatusChoices

from .forms import ProductForm,DeliveryAddressForm

from django.db.models import Q

from django.utils import timezone

from django.utils.decorators import method_decorator

from django.core.paginator import Paginator

from authentication.custom_permissions import allowed_roles

from loop_and_bloom.utility import generate_order_id

from payment.models import Payment

from django.contrib import messages

# Create your views here.

class HomeView(View):

    template='products/home.html'

    page='Home'

    # @login_required(login_url='login')
    def get(self,request,*args,**Kwargs):

        # flowers=Flower.objects.all()

        flowers=Flower.objects.filter(active_status=True).select_related('category','flower_type','color')[:4]

        categories = Category.objects.all()

        query=request.GET.get('query')

        search_results=None

        if query:

            search_results=flowers.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(category__name__icontains=query) | Q(color__name__icontains=query) | Q(flower_type__name__icontains=query))

        data={'page':self.page, 'flowers':flowers,'categories':categories,'search_results':search_results,'query':query}

        return render(request,self.template,context=data)

@method_decorator(allowed_roles(['Admin']),name='dispatch')
class AddProductView(View):

    template='products/add-product.html'

    page='Add Product'

    form_class=ProductForm

    def get(self,request,*args,**kwargs):

        form=self.form_class()

        data={'page':self.page,'form':form}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        form=self.form_class(request.POST,request.FILES)

        if form.is_valid():

            form.save()

            messages.success(request,'Flower Created Successfully')

            return redirect('home')
        
        data={'form':form}

        return render(request,self.template,context=data)
    
class FlowerDetailsView(View):

    template='products/flower-details.html'

    page = 'Flower Details'

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        data={'flower':flower, 'page':self.page}

        return render(request,self.template,context=data)
    
@method_decorator(allowed_roles(['Admin']),name='dispatch')
class FlowerEditView(View):

    template='products/edit-flower.html'

    page='Edit Flower'

    form_class=ProductForm

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        form=self.form_class(instance=flower)

        data={'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        form=self.form_class(request.POST,request.FILES,instance=flower)

        if form.is_valid():

            form.save()

            messages.success(request,'Flower Updated Successfully')

            return redirect('flower-details',uuid=flower.uuid)
        
        data={'form':form}

        return render(request,self.template,context=data)

@method_decorator(allowed_roles(['Admin']),name='dispatch')
class FlowerDeleteView(View):

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        flower.active_status=False

        flower.save()

        messages.success(request,'Flower Deleted Successfully')

        return redirect('home')

@method_decorator(allowed_roles(['Admin']),name='dispatch')
class DeletedFlowersView(View):

    template = 'products/deleted.html'

    page = 'Deleted Flowers'

    def get(self, request, *args, **kwargs):

        flowers = Flower.objects.filter(active_status=False).select_related('category','flower_type','color')

        paginator = Paginator(flowers, 10)

        page_number = request.GET.get('page')

        deleted_flowers = paginator.get_page(page_number)

        data = {'deleted_flowers': deleted_flowers,'page': self.page}

        return render(request,self.template,context=data)
    
@method_decorator(allowed_roles(['Admin']),name='dispatch')
class RestoreFlowerView(View):

    def post(self, request, *args, **kwargs):

        flower_uuid = kwargs.get('uuid')

        flower = get_object_or_404(Flower,uuid=flower_uuid,active_status=False)

        flower.active_status = True
        
        flower.save()

        return redirect('deleted-flowers')

@method_decorator(allowed_roles(['User']), name='dispatch')
class AddDeliveryAddressView(View):

    template = 'products/add-address.html'

    def get(self, request, *args, **kwargs):

        form = DeliveryAddressForm()

        data = {'form': form}

        return render(request, self.template, context=data)

    def post(self, request, *args, **kwargs):

        form = DeliveryAddressForm(request.POST)

        if form.is_valid():

            address = form.save(commit=False)

            address.user = request.user

            address.save()

            messages.success(request, 'Address Added Successfully')

            return redirect('address-list')

        data = {'form': form}

        return render(request, self.template, context=data)


@method_decorator(allowed_roles(['User']), name='dispatch')
class DeliveryAddressListView(View):

    template = 'products/address-list.html'

    def get(self, request, *args, **kwargs):

        addresses = DeliveryAddress.objects.filter(user=request.user)

        data = {'addresses': addresses}

        return render(request, self.template, context=data)


@method_decorator(allowed_roles(['User']), name='dispatch')
class UpdateDeliveryAddressView(View):

    template = 'products/add-address.html'

    def get(self, request, *args, **kwargs):

        uuid = kwargs.get('uuid')

        address = DeliveryAddress.objects.get(uuid=uuid,user=request.user)

        form = DeliveryAddressForm(instance=address)

        data = {'form': form}

        return render(request, self.template, context=data)

    def post(self, request, *args, **kwargs):

        uuid = kwargs.get('uuid')

        address = DeliveryAddress.objects.get(uuid=uuid,user=request.user)

        form = DeliveryAddressForm(request.POST,instance=address)

        if form.is_valid():

            form.save()

            messages.success(request, 'Address Updated Successfully')

            return redirect('address-list')

        data = {'form': form}

        return render(request, self.template, context=data)
    

@method_decorator(allowed_roles(['User']), name='dispatch')
class DeleteDeliveryAddressView(View):

    def get(self, request, *args, **kwargs):

        uuid = kwargs.get('uuid')

        address = DeliveryAddress.objects.get(uuid=uuid,user=request.user)

        address.delete()

        messages.success(request, 'Address Deleted Successfully')

        return redirect('address-list')

@method_decorator(allowed_roles(['User']),name='dispatch')
class AddToWishList(View):

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        wishlist=WishList.objects.get(user=request.user)

        wishlist.flowers.add(flower)

        messages.success(request,'Flower Added...')

        return redirect('home')

@method_decorator(allowed_roles(['User']),name='dispatch')
class RemoveFromWishList(View):

    def get(self,request,*args,**kwargs):
    
        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        wishlist=WishList.objects.get(user=request.user)

        wishlist.flowers.remove(flower)

        messages.success(request,'Flower Removed...')

        return redirect('home')

@method_decorator(allowed_roles(['User']),name='dispatch')
class WishListView(View):

    template='products/wishlist.html'

    page = 'Wishlist'

    def get(self,request,*args,**kwargs):

        wishlist_items=request.user.wishlist.flowers.all()

        data={'wishlist_items':wishlist_items,'page':self.page}

        return render(request,self.template,context=data)

@method_decorator(allowed_roles(['User']),name='dispatch')
class AddToCart(View):

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        if flower.is_available:

            cart=Cart.objects.get(user=request.user)

            cart.flowers.add(flower)

            messages.success(request,'Added to Cart')

            return redirect('home')

        else:

            messages.error(request,'Flower is not available')

            return redirect('home')

@method_decorator(allowed_roles(['User']),name='dispatch')
class RemoveFromCart(View):

    def get(self,request,*args,**kwargs):
    
        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        cart=Cart.objects.get(user=request.user)

        cart.flowers.remove(flower)

        messages.success(request,'Removed From Cart')

        return redirect('home')

@method_decorator(allowed_roles(['User']),name='dispatch')
class CheckoutView(View):

    template='products/checkout.html'

    page = 'Checkout'

    def get(self,request,*args,**kwargs):

        user = request.user

        if not user.phone:

            messages.error(request,'Please add your phone number before checkout.')

            return redirect('Profile')

        if not user.phone_verified:

            messages.error(request,'Please verify your phone number before checkout.')
            
            return redirect('profile')

        flowers = request.user.cart.flowers.all()

        total_price = request.user.cart.get_total

        if total_price<=0 or not flowers.exists():

            messages.error(request, 'Your cart is empty. Please add flowers before checkout.')

            return redirect('home')

        order_id=generate_order_id()

        flowers_ids = flowers.values_list('id',flat=True)

        already_order = Order.objects.filter(user=user,flowers__in=flowers_ids,order_placed=False)

        if already_order.exists():

            order=already_order.first()

        else:

            order = Order.objects.create(user=user,order_id=order_id,total_price=total_price)

            order.flowers.add(*flowers)

        messages.success(request,'Checkedout Successfully')

        data={'order':order,'page':self.page}

        return render(request,self.template,context=data)

class PlaceOrderView(View):

    def post(self,request,*args,**kwargs):

        order_uuid = kwargs.get('uuid')

        address_uuid = request.POST.get('address')

        payment_method = request.POST.get('payment')

        order = Order.objects.get(uuid=order_uuid)

        address = DeliveryAddress.objects.get(uuid=address_uuid)

        order.delivery_address = address

        order.payment_option = payment_method

        order.save()

        payment_exists = Payment.objects.filter(order=order)

        if payment_exists.exists():

            payment = payment_exists.first()

        else:

            payment=Payment.objects.create(order=order,amount=order.total_price)

        if payment_method=='Online':

            return redirect('razorpay',uuid=payment.uuid)

        messages.success(request,'Successfully Placed Order')

        return redirect('home')

@method_decorator(allowed_roles(['User', 'Admin']), name='dispatch')
class OrderView(View):

    template = 'products/orders.html'

    page = 'Orders'

    def get(self, request, *args, **kwargs):

        order_list = (Order.objects.filter(user=request.user).prefetch_related('flowers'))

        paginator = Paginator(order_list, 5)

        page_number = request.GET.get('page')

        orders = paginator.get_page(page_number)

        data = {'orders': orders,'page': self.page}

        return render(request, self.template, context=data)

@method_decorator(allowed_roles(['User', 'Admin']), name='dispatch')
class OrderDetailView(View):

    template = 'products/order-detail.html'

    def get(self, request, order_id, *args, **kwargs):

        order = get_object_or_404(Order.objects.prefetch_related('flowers'),order_id=order_id,user=request.user)

        data = {'order': order}

        return render(request,self.template,context=data)

@method_decorator(allowed_roles(['User']), name='dispatch')
class CancelOrderView(View):

    def post(self, request, *args, **kwargs):

        order_id = kwargs.get('order_id')

        order = get_object_or_404(Order,order_id=order_id,user=request.user)

        if order.status in [OrderStatusChoices.PLACED,OrderStatusChoices.PROCESSING]:

            order.status = OrderStatusChoices.CANCELLED

            order.save()

        return redirect('orders')

@method_decorator(allowed_roles(['Admin']), name='dispatch')
class AdminOrderView(View):

    template = 'products/admin-order.html'

    page = 'Orders'

    def get(self,request,*args,**kwargs):

        order_list = (Order.objects.all())

        paginator = Paginator(order_list, 10)
        
        page_number = request.GET.get('page')

        orders = paginator.get_page(page_number)

        data = {'orders':orders,'page':self.page}

        return render(request,self.template,context=data)


@method_decorator(allowed_roles(['Admin']), name='dispatch')
class AdminOrderLookupView(View):

    template = 'products/admin-order-lookup.html'

    def get(self,request,*args,**kwargs):

        data ={'status_choices': OrderStatusChoices.choices}

        return render(request,self.template,context=data,)

    def post(self,request,*args,**kwargs):

        order_id = request.POST.get('order_id')

        order = get_object_or_404(Order,order_id=order_id)

        if request.POST.get('action') == 'update_status':

            new_status = request.POST.get('status')

            order.status = new_status

            if new_status == OrderStatusChoices.SHIPPED:
                
                order.delivery_partner_name = request.POST.get('delivery_partner_name')

                order.tracking_id = request.POST.get('tracking_id')

                order.shipped_at = timezone.now()

            if new_status == OrderStatusChoices.DELIVERED:

                order.delivered_at = timezone.now()

            order.save()

        data={'order': order,'status_choices': OrderStatusChoices.choices}

        return render(request,self.template,context=data)

@method_decorator(allowed_roles(['Admin']), name='dispatch')
class CategoryListView(View):

    template = 'products/categories.html'

    page = 'Categories'

    def get(self, request, *args, **kwargs):

        categories = Category.objects.all().order_by('name')

        data = {'page': self.page,'categories': categories}

        return render(request, self.template, context=data)

@method_decorator(allowed_roles(['Admin']), name='dispatch')
class CategoryCreateView(View):

    template = 'products/category-form.html'

    page = 'Add Category'

    def get(self, request, *args, **kwargs):

        data = {'page': self.page}

        return render(request, self.template, context=data)

    def post(self, request, *args, **kwargs):

        name = request.POST.get('name')

        if Category.objects.filter(name__iexact=name).exists():

            messages.error(request, 'Category already exists.')

            return redirect('add-category')

        Category.objects.create(name=name)

        messages.success(request, 'Category added successfully.')

        return redirect('categories')

@method_decorator(allowed_roles(['Admin']), name='dispatch')
class CategoryEditView(View):

    template = 'products/category-form.html'

    page = 'Edit Category'

    def get(self, request, uuid, *args, **kwargs):

        category = get_object_or_404(Category, uuid=uuid)

        data = {'page': self.page,'category': category}

        return render(request, self.template, context=data)

    def post(self, request, uuid, *args, **kwargs):

        category = get_object_or_404(Category, uuid=uuid)

        name = request.POST.get('name')

        if Category.objects.filter(name__iexact=name).exclude(id=category.id).exists():

            messages.error(request, 'Category already exists.')

            return redirect('edit-category', uuid=uuid)

        category.name = name

        category.save()

        messages.success(request, 'Category updated successfully.')

        return redirect('categories')

@method_decorator(allowed_roles(['Admin']), name='dispatch')
class CategoryDeleteView(View):

    def get(self, request, uuid, *args, **kwargs):

        category = get_object_or_404(Category, uuid=uuid)

        category.delete()

        messages.success(request, 'Category deleted successfully.')

        return redirect('categories')