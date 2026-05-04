from django.urls import path, include
from . import views
urlpatterns = [
    path('',views.index,name='index'),
    path('register',views.register,name='register'),
    path('notes',views.notes,name='notes'),
    path('logout',views.logout_view,name='logout'),
]
