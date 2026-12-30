from django.urls import path
from .views import *
urlpatterns=[
    path('',home,name='home'),
    path('news/',news,name='news'),
    path('event/',event,name='event'),
    path('about/',about,name='about'),
]