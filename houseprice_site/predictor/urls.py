from django.urls import path
from . import views  # import views from the same folder

urlpatterns = [
    path('', views.home, name='home'),  # call the 'home' function from views
]
