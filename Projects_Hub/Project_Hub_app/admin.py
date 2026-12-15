from django.contrib import admin
from .models import Innovators,Investors,F_projects

# Register your models here.
admin.site.register(Investors)
admin.site.register(Innovators)
admin.site.register(F_projects)