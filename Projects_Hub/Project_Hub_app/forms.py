from django import forms 
from Project_Hub_app.models import Innovators,Investors

# form of Users 
class InnovatorsForm(forms.ModelForm):
    class Meta:
        model = Innovators 
        fields =['bio','location','tel']


class InvestorsForm(forms.ModelForm):
    class Meta:
        model = Investors 
        fields = ['company','location','tel']
        