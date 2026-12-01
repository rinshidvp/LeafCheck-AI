from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard_view, name='dashboard'),
    path('api/scan/', views.scan_leaf_api, name='scan_leaf_api'),
    path('api/scans/', views.get_scans_api, name='get_scans_api'),
]
