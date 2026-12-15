from django import forms 
from Project_Hub_app.models import Innovators,Investors,F_projects
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


#form to register user
class RegistrationForm(UserCreationForm):
    ROLE_CHOICES =[("innovator","Innovator"),("investor","Investor")]
    role = forms.ChoiceField(choices=ROLE_CHOICES ,widget=forms.RadioSelect)
    class Meta:
        model = User 
        fields =("username","email")


# form of Users profiles
class InnovatorsForm(forms.ModelForm):
    class Meta:
        model = Innovators 
        fields =['bio','location','tel']


class InvestorsForm(forms.ModelForm):
    class Meta:
        model = Investors 
        fields = ['company','location','tel']


class PostForm(forms.ModelForm):
    class Meta:
        model = F_projects 
        fields = ['cardTag','matSymbol','cardTitle','cardDesc','avatar']
        