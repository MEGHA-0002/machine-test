from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from django.contrib.auth.hashers import make_password
from backend.mongo import users_collection
from uuid import uuid4
from datetime import datetime
from rest_framework.permissions import IsAuthenticated


class SignupView(APIView):
    # user registration
    permission_classes = []

    def post(self, request):
        # Read user credentials
        email = request.data.get("email")
        password = request.data.get("password")

        # Validate required fields
        if not email or not password:
            return Response({"error": "Email and password required"}, status=400)

        # Prevent duplicate users
        if users_collection.find_one({"email": email}):
            return Response({"error": "User already exists"}, status=400)

        # Store user data in MongoDB with hashed password
        users_collection.insert_one({
            "id": str(uuid4()),
            "email": email,
            "password": make_password(password),
            "created_at": datetime.utcnow()
        })

        # Create user for authentication support
        user = User.objects.create_user(username=email, password=password)

        # Generate authentication token for the user
        Token.objects.create(user=user)

        return Response({"message": "User registered successfully"})


class LoginView(APIView):
    # Public endpoint for user login
    permission_classes = []

    def post(self, request):
        # Extract login credentials
        email = request.data.get("email")
        password = request.data.get("password")

        # Verify user exists
        try:
            user = User.objects.get(username=email)
        except User.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=401)

        # Validate user password
        if not user.check_password(password):
            return Response({"error": "Invalid credentials"}, status=401)

        # Return existing token or create a new one
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key})


class MeView(APIView):
    # Protected endpoint to fetch logged-in user details
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Return authenticated user's email
        return Response({
            "email": request.user.username
        })
