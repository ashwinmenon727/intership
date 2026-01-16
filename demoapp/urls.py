from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
]
urlpatterns += [
    path('about/', views.about, name='about'),

]
urlpatterns += [
    path('page2/', views.page2, name='page2'),  

]
urlpatterns += [
    path('login/', views.login, name='login'),
]