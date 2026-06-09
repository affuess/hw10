"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from sales import views
from sales.models import Customer, Seller, Product, Sale
from sales.forms import CustomerForm, SellerForm, ProductForm, SaleForm

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index_view, name='index'),
    path('reports/', views.reports_view, name='reports'),
    path('seed/', views.seed_view, name='seed'),

    path('customer/edit/<int:pk>/', views.edit_view, {'model_class': Customer, 'form_class': CustomerForm, 'template_name': 'sales_templates/form.html'}),
    path('seller/edit/<int:pk>/', views.edit_view, {'model_class': Seller, 'form_class': SellerForm, 'template_name': 'sales_templates/form.html'}),
    path('product/edit/<int:pk>/', views.edit_view, {'model_class': Product, 'form_class': ProductForm, 'template_name': 'sales_templates/form.html'}),
    path('sale/edit/<int:pk>/', views.edit_view, {'model_class': Sale, 'form_class': SaleForm, 'template_name': 'sales_templates/form.html'}),

    path('customer/delete/<int:pk>/', views.delete_view, {'model_class': Customer}),
    path('seller/delete/<int:pk>/', views.delete_view, {'model_class': Seller}),
    path('product/delete/<int:pk>/', views.delete_view, {'model_class': Product}),
    path('sale/delete/<int:pk>/', views.delete_view, {'model_class': Sale}),
]
