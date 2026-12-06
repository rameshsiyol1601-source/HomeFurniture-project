from django.urls import path
from . import views
urlpatterns = [
    path('login/', views.login_view),
    path('register/', views.register_view),
    path('logout/', views.logout_view, name='logout'),
    path('',views.home),
    path('about/',views.about),
    path('contact/',views.contact),
    path('categories/',views.categories),
    path('services/',views.services),
    path('terms/',views.terms)
]
