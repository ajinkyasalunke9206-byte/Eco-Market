from django import forms
from .models import Product , Cart
class profileForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

class cartForm(forms.ModelForm):
    class Meta:
        model = Cart
        fields = '__all__'