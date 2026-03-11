import os
import django
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

try:
    print("Running migrate catalog...")
    call_command('migrate', 'catalog', interactive=False)
    print("Done!")
except Exception as e:
    import traceback
    traceback.print_exc()
