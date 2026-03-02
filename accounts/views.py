from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.views import View
from django.views.generic import ListView
from .models import User
from .forms import UserLoginForm, UserRegisterForm, UserUpdateForm

# -----------------------------
# LOGIN VIEW
# -----------------------------
class UserLoginView(View):
    template_name = 'accounts/login.html'

    def get(self, request):
        form = UserLoginForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect('dashboard:home')
            else:
                form.add_error(None, 'Invalid username or password')
        return render(request, self.template_name, {'form': form})

# -----------------------------
# LOGOUT VIEW
# -----------------------------
@login_required
def user_logout(request):
    logout(request)
    return redirect('accounts:login')

# -----------------------------
# REGISTER VIEW
# -----------------------------
class UserRegisterView(View):
    template_name = 'accounts/register.html'

    def get(self, request):
        form = UserRegisterForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard:home')
        return render(request, self.template_name, {'form': form})

# -----------------------------
# PROFILE VIEW
# -----------------------------
@login_required
def profile_view(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('accounts:profile')
    else:
        form = UserUpdateForm(instance=request.user)
    return render(request, 'accounts/profile.html', {'form': form})

# -----------------------------
# USER LIST VIEW (ADMIN ONLY)
# -----------------------------
class UserListView(ListView):
    model = User
    template_name = 'accounts/user_list.html'
    context_object_name = 'users'

    def get_queryset(self):
        if self.request.user.is_superuser:
            return User.objects.all()
        else:
            return User.objects.none()
