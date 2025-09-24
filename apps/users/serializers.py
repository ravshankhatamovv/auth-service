from rest_framework import serializers
from .models import User
from .grpc_client import create_doctor_in_clinic

ROLE_CHOICES = [
        ("doctor", "Doctor"),
        ("nurse", "Nurse"),
        ("moderator", "Moderator"),
    ]

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ("id", "username", "full_name","password")

    def create(self, validated_data):
        password = validated_data.pop("password")
        username=validated_data.pop("username")
        full_name = validated_data.pop("full_name")
        user = User.objects.create_user(password=password, role="visitor", username=username, full_name=full_name)
        return user


class StaffRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    specialization= serializers.CharField(required=False)
    clinic_name=serializers.CharField(required=False)
    phone_number=serializers.CharField(required=False)
    role=serializers.ChoiceField(choices=ROLE_CHOICES,)

    class Meta:
        model = User
        fields = ("id", "username", "role", "full_name","password","specialization", "clinic_name","phone_number")

    def create(self, validated_data):
        password = validated_data.pop("password")
        role=validated_data.pop("role")
        username=validated_data.pop("username")
        full_name = validated_data.pop("full_name")
        specialization=validated_data.pop("specialization")
        clinic_name=validated_data.pop("clinic_name")
        user = User.objects.create_user(password=password, role=role, username=username, full_name=full_name)
        if user.role == "doctor":
            create_doctor_in_clinic(user.id, specialization, clinic_name, full_name)
        return user
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "role", "full_name")

