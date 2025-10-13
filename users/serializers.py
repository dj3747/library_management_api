from rest_framework import serializers
from .models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    """Сериалайзер для отображения информации о пользователе."""

    class Meta:
        model = CustomUser
        fields = ["id", "email", "is_active", "date_joined"]


class RegisterSerializer(serializers.ModelSerializer):
    """Сериалайзер для регистрации пользователя."""

    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = CustomUser
        fields = ["email", "password"]

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"]
        )
        return user