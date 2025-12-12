from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from userauths import views as userauths_view

urlpatterns = [
    path('user/token/', userauths_view.MyTokenObtainPairView.as_view()),
    path('user/token/refresh/', TokenRefreshView.as_view()),
    path('user/register/', userauths_view.RegisterView.as_view()),
    path('user/password-reset/<email>/', userauths_view.PasswordRestEmailVerifyView.as_view()),
    path('user/password-change/', userauths_view.PasswordChangeView.as_view()),
    path('user/profile/<user_id>/', userauths_view.ProfileView.as_view()),

]