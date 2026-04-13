from django.urls import path
from . import views
from .views import ProductListView, ProductDetailView, ProductCreateView, ProductUpdateView, ProductDeleteView

urlpatterns = [
    #path('', views.HomePageView.as_view(), name='homepage'),
   # path('about/', views.about_page, name='about'),
    #path('product/<int:product_id>/', views.product_details, name='product_details'),
   # path('create/', views.create_product, name='create_product'),
    #path('remove/<int:product_id>/', views.remove_product, name='remove_product'),
    #path('update/<int:product_id>/', views.update_product, name='update_product'),

    path("", ProductListView.as_view(), name='homepage'),
    path('product/<int:pk>/', ProductDetailView.as_view(), name='product_details'),
    path('create/', ProductCreateView.as_view(), name='create_product'),
    #path('update/<int:pk>/', ProductUpdateView.as_view(), name='update_product'),
    path('delete/<int:pk>/', ProductDeleteView.as_view(), name='remove_product'),
    path('about/', views.AboutPageView.as_view(), name='about'),
    path('create_with_form/', views.create_product_with_form, name='create_product_with_form'),
    path('create_products/', views.create_products, name='create_products'),
    path('update_form/<int:product_id>/', views.update_form, name='update_form'),
    path('update_productz/<int:product_id>/', views.update_productz, name='update_productz'),

]