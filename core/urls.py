from django.contrib import admin
from django.urls import path
from accounts.views import RegisterView, LoginView, DeleteUserView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('delete_user/', DeleteUserView.as_view()),
]
