from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .utils import hash_password
from .utils import check_password
from .jwt import create_token

class RegisterView(APIView):
    def post(self, request):
        data = request.data
        if data['password'] != data['password_repeat']:
            return Response({"error": "Passwords do not match"}, status=400)

        user = User.objects.create(
            email=data['email'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            password_hash=hash_password(data['password'])
        )
        return Response({"id": user.id})

class LoginView(APIView):
    def post(self, request):
        user = User.objects.filter(email=request.data['email'], is_active=True).first()
        if not user:
            return Response(status=401)

        if not check_password(request.data['password'], user.password_hash):
            return Response(status=401)

        token = create_token(user.id)
        return Response({"token": token})

class DeleteUserView(APIView):
    def delete(self, request):
        user = getattr(request, "user", None)
        if not user or user.is_anonymous:
            return Response({"detail": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
        
        user.is_active = False
        user.save()
        return Response({"detail": "User soft-deleted"}, status=status.HTTP_204_NO_CONTENT)

