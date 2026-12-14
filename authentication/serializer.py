from .models import user_info
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password

class Userserializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True, validators=[validate_password])
    class Meta:
        model =user_info
        fields ='__all__'

