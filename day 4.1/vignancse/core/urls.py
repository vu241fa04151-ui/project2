from django.urls import path
from .import views

urlpatterns = [
    path('home/', views.homepage),
    path('about/', views.about),
    path('contact/',views.contact),
    path('services/',views.services),
    path('studentcreate/',views.studentcreate , name="sc"),
]