from django.urls import path
from .views import UserLoginView, user_logout, UserRegisterView, profile_view, UserListView

app_name = 'accounts'

urlpatterns = [
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', user_logout, name='logout'),
    path('register/', UserRegisterView.as_view(), name='register'),
    path('profile/', profile_view, name='profile'),
    path('users/', UserListView.as_view(), name='user_list'),
]
