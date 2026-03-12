from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from .models import Product, Category
from django.db.models.functions import Lower
from django.core.cache import cache
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_headers, vary_on_cookie

@method_decorator(cache_page(60 * 15), name='dispatch')
@method_decorator(vary_on_cookie, name='dispatch')
@method_decorator(vary_on_headers('HX-Request'), name='dispatch')
class ProductListView(ListView):
    model = Product
    template_name = 'catalog/product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_template_names(self):
        action = self.request.GET.get('action')
        if action == 'get_cart':
            return ['cart/cart_modal.html']
        if self.request.htmx:
            return ['catalog/partials/product_list_content.html']
        return ['catalog/product_list.html']

    def get_queryset(self):
        queryset = super().get_queryset().filter(is_active=True)
        
        # Search filtering
        search_query = self.request.GET.get('search', '').strip()
        if search_query:
            search_terms = search_query.split()
            search_filter = Q()
            
            # For SQLite, we must use annotation with Lower() for Cyrillic case-insensitivity
            queryset = queryset.annotate(
                name_low=Lower('name'),
                short_desc_low=Lower('short_description'),
                desc_low=Lower('description'),
                cat_low=Lower('category__name')
            )
            
            for term in search_terms:
                term_low = term.lower()
                term_filter = (
                    Q(name_low__contains=term_low) | 
                    Q(short_desc_low__contains=term_low) |
                    Q(desc_low__contains=term_low) |
                    Q(cat_low__contains=term_low)
                )
                search_filter &= term_filter
            queryset = queryset.filter(search_filter)
            
        # Category filtering
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Cache categories list for 1 hour
        categories = cache.get('catalog_categories')
        if categories is None:
            categories = list(Category.objects.filter(is_active=True))
            cache.set('catalog_categories', categories, 60 * 60)
            
        from apps.cart.cart import Cart
        context['categories'] = categories
        context['current_category'] = self.request.GET.get('category')
        context['cart'] = Cart(self.request)
        return context

@method_decorator(cache_page(60 * 15), name='dispatch')
@method_decorator(vary_on_cookie, name='dispatch')
@method_decorator(vary_on_headers('HX-Request'), name='dispatch')
class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'

    def get_template_names(self):
        if self.request.htmx:
            return ['catalog/partials/product_detail_content.html']
        return ['catalog/product_detail.html']

    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from apps.cart.cart import Cart
        context['cart'] = Cart(self.request)
        return context

class ProductCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Product
    fields = ['category', 'name', 'slug', 'description', 'short_description', 'price', 'old_price', 'pv', 'image', 'stock', 'is_active', 'is_featured']
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('catalog:product_list')

    def test_func(self):
        return self.request.user.is_staff
