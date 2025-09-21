from rest_framework import generics,permissions,status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from .models import BlogPost
from .serializers import UserSerializer, BlogSerializer
from django.contrib.auth import authenticate

User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            refresh =RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
            })
        return Response({"detail": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
    
class BlogListView(generics.ListAPIView):
        queryset = BlogPost.objects.all()
        serializer_class = BlogSerializer

class BlogCreateView(generics.CreateAPIView):
        serializer_class = BlogSerializer
        def perform_create(self, serializer):
            if (self.request.user):
                serializer.save(author=self.request.user)
            

class BlogUpdateView(generics.RetrieveAPIView):
        queryset = BlogPost.objects.all()
        serializer_class = BlogSerializer
