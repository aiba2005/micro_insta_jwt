from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = (
            "id", "username", "email", "password",
            "first_name", "last_name",
            "age", "phone_number", "bio", "image", "website"
        )

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class MeSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id", "username", "email",
            "first_name", "last_name",
            "age", "phone_number", "bio", "image", "website"
        )
