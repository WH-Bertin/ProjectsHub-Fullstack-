from django.db import models
from django.contrib.auth.models import User
from django.conf import Settings 
from django.core.exceptions  import ValidationError
from django.core.validators import MinValueValidator,MaxValueValidator

# Create your models here.
class F_projects(models.Model): # model for featured projets
    cardTag = models.CharField(max_length=15)
    matSymbol = models.CharField(max_length =50)
    cardTitle = models.CharField(max_length = 40)
    cardDesc = models.CharField(max_length =500)
    avatar = models.CharField(max_length = 5)
    authorName = models.CharField (max_length = 20)


class Innovators(models.Model):
    user = models.OneToOneField(User , on_delete=models.CASCADE , related_name="innovator")
    bio = models.TextField(max_length=500 , blank= True)
    location = models.CharField(max_length=30 , blank= True)
    tel = models.IntegerField( blank=False)

    def clean(self):
        # checks if innovator has other investor profile
        if not self.user_id :
             return
        if hasattr(self.user, 'investor'):  
            raise ValidationError("This user in already registed as  investor")

    def save(self,*args,**kwargs):
        self.full_clean()  #forces clean method before saving
        super().save(*args,**kwargs)

    def __str__(self):
            return f"Innovator: {self.user.username if self.user_id else "New innovator"}"

class Investors(models.Model):
     user = models.OneToOneField(User,
                                 on_delete=models.CASCADE,
                                 related_name="investor"
                                 )
     company = models.CharField(max_length=20 , blank=True)
     location  = models.CharField(max_length=30 , blank=True)
     tel = models.IntegerField( blank=False)

     def clean(self):

          if not self.user_id :
             return

          if hasattr(self.user ,"innovator"):
               raise ValidationError("This user in already registed as  innovator")

     def save(self,*args,**kwargs):
          self.full_clean()
          super().save(*args,**kwargs)

     def __str__(self):
          return f"Investor: {self.user.username if self.user_id else "New innovator"}"
     
