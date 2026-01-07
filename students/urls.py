from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('add/',views.add_student, name='add'),
    path('view/',views.view_student, name='view'),
]