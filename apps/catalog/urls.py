from django.urls import path
from . import views

from django.views.generic import TemplateView

app_name = 'catalog'

urlpatterns = [
    path('', views.ProductListView.as_view(), name='product_list'),
    path('add/', views.ProductCreateView.as_view(), name='product_add'),
    path('confed/', TemplateView.as_view(template_name='catalog/privacy_policy.html'), name='privacy_policy'),
    path('<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
]
