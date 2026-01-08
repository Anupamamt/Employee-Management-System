from django.urls import path
from .views import ChangePasswordView,SignupView

urlpatterns = [
    path("signup/", SignupView.as_view()),
    path("change-password/", ChangePasswordView.as_view(), name="change-password"),
]
