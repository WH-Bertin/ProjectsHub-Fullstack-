from django.contrib.auth.models import User 
from rest_framework import serializers
from .models import F_projects,Innovators,Investors 


class F_projectsSerializer(serializers.ModelSerializer):
    # show author username never accept it as input 
    
    authorName = serializers.ReadOnlyField(source="authorName.username")
    avatar = serializers.SerializerMethodField()

    class Meta:
        model = F_projects 
        fields = ["id","cardTitle","cardDesc","avatar","created_at","updated_at","authorName"]

    # method syntax get_<field>
    def get_avatar(self,obj):
        if obj.authorName and getattr(obj.authorName,"user",None):
            return obj.authorName.user.username[:2].upper()
        return ""
    # function to validate title (name of funct validate_<fieldname>)
    def validate_cardTitle(self,value):
        if len(value.strip())<3:
            raise serializers.ValidationError("the title must have atleast 3 character")
        return value 

class InnovatorsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Innovators
        fields = ["bio","location","tel"]

class InvestorsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Investors 
        fields = ["company","location","tel"]

class MeSerializer(serializers.ModelSerializer):
    profile = serializers.SerializerMethodField()
    profile_type = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id","username","email","profile_type","profile"]

    def get_profile_type(self,obj):
        if hasattr(obj, "innovator"):
            return "innovator"
        if hasattr(obj,"investor"):
            return "investor"

    def get_profile(self,obj):
        if hasattr(obj, "innovator"):
            return InnovatorsSerializer(obj.innovator).data
        if hasattr(obj,"investor"):
            return InvestorsSerializer(obj.investor).data
        return None 