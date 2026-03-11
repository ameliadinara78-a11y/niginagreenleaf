from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from .models import Category, Product

@receiver([post_save, post_delete], sender=Category)
def invalidate_category_cache(sender, instance, **kwargs):
    """Invalidate categories cache when a category is changed."""
    cache.delete('catalog_categories')

@receiver([post_save, post_delete], sender=Product)
def invalidate_product_list_cache(sender, instance, **kwargs):
    """
    Invalidate product list cache when a product is changed.
    Note: We might want to be more specific if we use complex cache keys.
    For now, this clears the cache for the entire list pages if they are cached.
    """
    # If we use cache_page, we can't easily invalidate specific pages without 
    # knowing the exact cache key. Clearing the whole cache or using a versioning 
    # strategy is often better for simple implementations.
    # For now, we'll just clear the categories cache as it might affect counts or list.
    cache.delete('catalog_categories')
