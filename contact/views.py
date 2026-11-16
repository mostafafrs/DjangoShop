from .forms import CustomUserCreationForm
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView

class Register(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/register.html' 
    success_url = reverse_lazy('login')  

