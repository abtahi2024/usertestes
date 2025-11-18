from djoser.serializers import UserCreateSerializer,UserSerializer
from rest_framework import serializers

class NewUserCreateSerializer(UserCreateSerializer):
    profile_image=serializers.ImageField()
    class Meta(UserCreateSerializer.Meta):
        fields=['id','profile_image','email','password','first_name','last_name','address','phone_number']


class CurrentUserSerializer(UserSerializer):
    profile_image=serializers.ImageField()
    class Meta(UserSerializer.Meta):
        fields=['id','profile_image','email','first_name','last_name','address','phone_number']