
from django.contrib.auth.views import LoginView as DjangoLoginView, LogoutView as DjangoLogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class LoginView(DjangoLoginView):
    template_name = 'accounts/login.html'

class LogoutView(DjangoLogoutView):
    next_page = 'login'


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/profile.html'
