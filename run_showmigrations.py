import os
import sys

# Add current directory to path
sys.path.append(os.getcwd())

# Set settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django
django.setup()

from django.core.management import call_command
import io

out = io.StringIO()
err = io.StringIO()

try:
    call_command('showmigrations', stdout=out, stderr=err)
    print("STDOUT:")
    print(out.getvalue())
    print("STDERR:")
    print(err.getvalue())
except Exception as e:
    print(f"FAILED: {e}")
