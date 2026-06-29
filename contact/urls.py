from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/flow', views.save_flow_api, name='save_flow_api'), # Ee path frontend dashboard save button ki match avtundi
]