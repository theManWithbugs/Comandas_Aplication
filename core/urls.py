from django.urls import path
from core import views
from core.views import *

urlpatterns = [
    # path('', views.home, name='home_page'),
    path('', views.index, name='index'),
    path('imprimir/', views.imprimir, name='imprimir'),
]