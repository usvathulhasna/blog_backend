from django.urls import path
from .views import RegisterView,LoginView,BlogListView, BlogCreateView, BlogUpdateView

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="Register"),
    path("auth/login/", LoginView.as_view(), name="Login"),

    path("blogs/", BlogListView.as_view(), name="blog-list"),
    path("blogs/create/",BlogCreateView.as_view(), name= "blog-create"),
    path("blogs/update/<uuid:pk>/", BlogUpdateView.as_view(), name="blog-update"),

]
