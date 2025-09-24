from rest_framework import generics, decorators, response, viewsets
from rest_framework.permissions import IsAuthenticated , AllowAny
from .serializers import RegisterSerializer, UserSerializer, StaffRegisterSerializer
from .models import User
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
User = get_user_model()

# if user.role == "doctor":
#     response = clinic_stub.create_doctor(
#         user_id=user.id,
#         specialization=request.data.get("specialization"),
#         clinic_name=request.data.get("clinic_name"),
#     )

class UserViewSet(viewsets.GenericViewSet):
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == "register":
            return RegisterSerializer
        elif self.action == "staff_register":
            return StaffRegisterSerializer
        return UserSerializer

    # --- Register (AllowAny) ---
    @decorators.action(detail=False, methods=["post"], permission_classes=[AllowAny])
    def register(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return response.Response(UserSerializer(user).data)

    # --- Staff register ---
    @decorators.action(detail=False, methods=["post"])
    def staff_register(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return response.Response(UserSerializer(user).data)

    # --- Me (current user) ---
    @decorators.action(detail=False, methods=["get"])
    def me(self, request):
        return response.Response(UserSerializer(request.user).data)

    # --- Nurses list ---
    @decorators.action(detail=False, methods=["get"])
    def nurses(self, request):
        nurses = User.objects.filter(role="nurse")
        serializer = UserSerializer(nurses, many=True)
        return response.Response(serializer.data)
    

# Extend token to include role, id
class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # required for middleware
        token["user_id"] = user.id
        token["role"] = user.role
        token["username"] = user.username
        return token

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
