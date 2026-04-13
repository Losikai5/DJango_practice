from django.shortcuts import render
from django.http import HttpResponse,HttpRequest
from django.urls import reverse_lazy
from .models import Product
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import ProductForm, ProductCreateForm,UpdateProduct,updateProductForm
# Create your views here.
class HomePageView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        content = "Losika" 
        title = "Home Page"
        
        products_list = Product.objects.all()
        return render(request,'products/index.html', 
                      {'content': content, 'title': title, 'products': products_list})
"""
def homepage(request: HttpRequest) -> HttpResponse:
    content = "Losika" 
    title = "Home Page"
    
    products_list = Product.objects.all()
    return render(request,'products/index.html', 
                  {'content': content, 'title': title, 'products': products_list})
"""
class ProductListView(ListView):
    model = Product
    template_name = 'products/index.html'
    context_object_name = 'products'

   # def get_queryset(self):
     #   return Product.objects.filter(price__gt= 1000000)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Home boy'
        return context



class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_details.html'
    context_object_name = 'product'

class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    template_name = 'products/create_product.html'
    fields = ['name', 'description', 'image_url', 'price']
    success_url = reverse_lazy('homepage')
  

    def form_valid(self, form):
        form.instance.name = form.instance.name.upper()
        response = super().form_valid(form)
        return response

class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    template_name = 'products/update_product.html'
    fields = ['name', 'description', 'image_url', 'price']
    success_url = reverse_lazy('homepage')

class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    success_url = reverse_lazy('homepage')

class AboutPageView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        title = "About Page"
        return render(request,'products/about.html', {'title': title})
            
def about_page(request:HttpRequest):
    title = "About Page"
    return render(request,'products/about.html', {'title': title})

def product_details(request:HttpRequest, product_id:int):
    product = get_object_or_404(Product, id=product_id)
    #product = Product.objects.get(id=product_id)
    return render(request,'products/product_details.html', {'product': product})

def create_product(request:HttpRequest):
    if request.method == 'POST':
        name = request.POST.get('name','')
        description = request.POST.get('description','')
        image_url = request.FILES.get('image_url')
        price = request.POST.get('price')
        new_product = Product(name=name, description=description, image_url=image_url, price=price)
        new_product.save()
        
        return redirect('homepage')
    else:
        return render(request, 'products/create_product.html')
    
def remove_product(request:HttpRequest, product_id:int):
    product = get_object_or_404(Product, id=product_id)
    #product = Product.objects.get(id=product_id)
    if request.method == 'POST':
        product.delete()
        return redirect('homepage')
    return render(request, 'products/confirm_delete.html', {'product': product})

def update_product(request:HttpRequest, product_id:int):
    product = get_object_or_404(Product, id=product_id)
    #product = Product.objects.get(id=product_id)
    
    if request.method == 'POST':
        product.name = request.POST.get('name','')
        product.description = request.POST.get('description','')
        product.price = request.POST.get('price','')
        if 'image_url' in request.FILES:
            product.image_url = request.FILES.get('image_url')
        product.save()
        
        return redirect('homepage')
    else:
        return render(request, 'products/update_product.html', {'product': product})  
    



#using forms for creating    
def create_product_with_form(request:HttpRequest):
    form = ProductCreateForm()
    if request.method == 'POST':
        form = ProductCreateForm(request.POST, request.FILES)
        if form.is_valid():
            Product.objects.create(**form.cleaned_data)
            return redirect('homepage')  
        else:
            form = ProductCreateForm()
    return render(request, 'products/create_product.html', {'form': form})

def create_products(request:HttpRequest):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('homepage')
    else:
        form = ProductForm()
    return render(request, 'products/create_product.html', {'form': form})


#using forms for update

def update_form(request:HttpRequest,product_id:int):
      product = get_object_or_404(Product, pk=product_id)
      if request.method == 'POST':
         form = updateProductForm(request.POST,request.FILES,instance=product)
         if form.is_valid():
             form.save()

             return redirect('homepage')
      else:
           form = updateProductForm(instance=product)
      return render(request,'products/update_product.html',{'form':form, "product": product}) 

def update_productz(request: HttpRequest, product_id: int):
    product = get_object_or_404(Product, pk=product_id)

    if request.method == "POST":
        form = UpdateProduct(request.POST, request.FILES)
        if form.is_valid():
            product.name = form.cleaned_data["name"]
            product.description = form.cleaned_data["description"]
            product.price = form.cleaned_data["price"]
            if form.cleaned_data.get("image_url"):
                product.image_url = form.cleaned_data["image_url"]
            product.save()
            return redirect("homepage")
    else:
        form = UpdateProduct(initial={
            "name": product.name,
            "description": product.description,
            "price": product.price,
        })

    return render(request, "products/update_product.html", {"form": form, "product": product})


#CBVS FOR UPDATE AND DELETE ARE INHERITED FROM DJANGO VIEWS, SO NO NEED TO CREATE FUNCTION BASED VIEWS FOR THEM UNLESS YOU WANT TO CUSTOMIZE THE LOGIC FURTHER.

class creat_product_with_cbv(View):
      template_name = 'products/create_product.html'
      form_class = ProductCreateForm()
      initial_values = {"key": "value"}


      def get(self, request: HttpRequest) -> HttpResponse:
          form = self.form_class(initial=self.initial_values)
          context = {
              'form': form
          }
          return render(request,'products/create_product.html', {'form': form}, context)
      
      def post(self, request: HttpRequest) -> HttpResponse:
            form = self.form_class(request.POST, request.FILES)
            if form.is_valid():
                Product.objects.create(**form.cleaned_data)
                return redirect('homepage')
            return render(request, self.template_name, {'form': form})


    
         
          
