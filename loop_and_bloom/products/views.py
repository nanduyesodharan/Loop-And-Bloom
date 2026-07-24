from django.shortcuts import render,redirect

from django.views import View

from .models import Flower

from .forms import ProductForm

from django.db.models import Q

# Create your views here.

class HomeView(View):

    template='products/home.html'

    page='Home'

    def get(self,request,*args,**Kwargs):

        # flowers=Flower.objects.all()

        flowers=Flower.objects.filter(active_status=True)

        potted_collections=flowers.filter(category__name='Potted Collection')

        bouquet_collections=flowers.filter(category__name='Bouquet Collection')

        query=request.GET.get('query')

        search_results=None

        if query:

            search_results=flowers.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(category__name__icontains=query) | Q(color__name__icontains=query) | Q(flower_type__name__icontains=query))

        data={'page':self.page, 'flowers':flowers, 'potted_collections':potted_collections, 'bouquet_collections':bouquet_collections,'search_results':search_results,'query':query}

        return render(request,self.template,context=data)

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

            return redirect('home')
        
        data={'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
class FlowerDetailsView(View):

    template='products/flower-details.html'

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        data={'flower':flower}

        return render(request,self.template,context=data)
    
class FlowerEditView(View):

    template='products/edit-flower.html'

    page='Edit Flower'

    form_class=ProductForm

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        form=self.form_class(instance=flower)

        data={'form':form}

        return render(request,self.template,context=data)
    
    def post(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        form=self.form_class(request.POST,request.FILES,instance=flower)

        if form.is_valid():

            form.save()

            return redirect('flower-details',uuid=flower.uuid)
        
        data={'form':form,'page':self.page}

        return render(request,self.template,context=data)
    
class FlowerDeleteView(View):

    def get(self,request,*args,**kwargs):

        uuid=kwargs.get('uuid')

        flower=Flower.objects.get(uuid=uuid)

        flower.active_status=False

        flower.save()

        return redirect('home')