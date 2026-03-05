from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('greet/<str:name>/', views.greet),
    path('messages/', views.message_list),
]