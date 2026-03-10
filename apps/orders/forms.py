from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    ru_prefix = forms.ChoiceField(choices=[('RU', 'RU'), ('BY', 'BY'), ('KZ', 'KZ'), ('TG', 'TG'), ('UZ', 'UZ'), ('KG', 'KG')], initial='RU')
    agreement_personal_data = forms.BooleanField(required=True)
    agreement_data_correct = forms.BooleanField(required=True)

    class Meta:
        model = Order
        fields = [
            'first_name', 'last_name', 'phone', 'email', 'ru_number',
            'delivery_method', 'region_city', 'pvz_city', 'pvz_street', 'pvz_house',
            'comment'
        ]
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # We'll handle field visibility with Alpine.js, but we might want to change required status
        # In a real app we would override clean() to validate depending on delivery_method.
        # But for now let's just make address fields optional in the form.
        for field in ['region_city', 'pvz_city', 'pvz_street', 'pvz_house']:
            self.fields[field].required = False
