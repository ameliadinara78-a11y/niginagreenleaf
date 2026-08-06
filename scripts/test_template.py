import django
from django.conf import settings
from django.template import Template, Context

settings.configure(
    TEMPLATES=[{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
    }]
)
django.setup()

t = Template("{{ pv|stringformat:'.2f' }}")
print("Rendered:", t.render(Context({'pv': 123.45})))
