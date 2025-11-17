from django.urls import path
from . import views

urlpatterns = [
    path('', views.reporting_dashboard_index, name='reporting_dashboard_index'),
    path('config/', views.reporting_dashboard_config, name='reporting_dashboard_config'),
]
