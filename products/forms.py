from django import forms

from products.models import Product
""""
class ProductForm(forms.Form):
    name = forms.CharField(max_length=100)
    description = forms.CharField(widget=forms.Textarea,attrs={'class': 'form-control mb-3'})
    price = forms.DecimalField(max_digits=10, decimal_places=2)
    image_url = forms.ImageField(widget=forms.FileInput(attrs={'class': 'form-control mb-3'}))
""" 
# this automatically saves the data to the database and also creates a form based on the model fields
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'image_url']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'image_url': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
# this is a form that does not automatically save to the database, we have to manually save it in the view        
class ProductCreateForm(forms.Form):
    name = forms.CharField(max_length=100)
    description = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control mb-3'}))
    price = forms.DecimalField(max_digits=10, decimal_places=2)
    image_url = forms.ImageField(widget=forms.FileInput(attrs={'class': 'form-control mb-3'}))

class updateProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'image_url']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'image_url': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }   
class UpdateProduct(forms.Form):
    name = forms.CharField(max_length=200)
    description = forms.CharField(
        max_length=200,
        widget=forms.Textarea(attrs={"rows": 3, "cols": 40})
    )
    price = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={"step": "0.01"})
    )
    image_url = forms.ImageField(required=False)
        