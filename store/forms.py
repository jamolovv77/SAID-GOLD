from django import forms
class CheckoutForm(forms.Form):
    full_name=forms.CharField(max_length=120,label='Номи пурра')
    phone=forms.CharField(max_length=40,label='Рақами телефон')
    address=forms.CharField(label='Суроғаи расондан',widget=forms.Textarea(attrs={'rows':3}))
    message=forms.CharField(required=False,label='Паёми иловагӣ',widget=forms.Textarea(attrs={'rows':2}))
