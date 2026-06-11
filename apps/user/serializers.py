from django.contrib.auth.hashers import make_password
from rest_framework import serializers

from .models import UserProfile

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [
            "id",
            "username",
            "password",
            "is_superuser",
            "email",
            "is_active",
            # "groups",
            # "user_permissions",
            "phone"
        ]
        extra_kwargs = {
            "id": {"read_only": True},
            "password": {"write_only": True},
            "is_superuser": {"default": False },
            "is_active": {"default": False },
            "username": {
                "min_length": 3,
                "max_length": 16,
                "error_messages": {
                    "unique": "该用户名已被使用，请选择其他用户名。"
                }
            },
        }
    def validate_password(self, value):
        if 4 <= len(value) <= 50:
            return make_password(value)
        raise serializers.ValidationError("密码长度在4-50之间")

