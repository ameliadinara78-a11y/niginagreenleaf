from django.urls import path
from . import views

from django.views.generic import TemplateView
from django.views.decorators.cache import cache_page

app_name = 'catalog'

urlpatterns = [
    path('', views.ProductListView.as_view(), name='product_list'),
    path('add/', views.ProductCreateView.as_view(), name='product_add'),
    path('confed/', cache_page(60 * 60 * 24)(TemplateView.as_view(template_name='catalog/privacy_policy.html')), name='privacy_policy'),
    path('<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
]
