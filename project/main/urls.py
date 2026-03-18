from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('',views.dashboard, name='dashboard'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/signup/',views.signup_view, name='signup'),
    path('accounts/logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('profile.picture/upload/', views.profile_pic_upload, name='profile_pic_upload'),
    path('book/', views.book_view, name='book_view'),
    path('books/<int:book_id>/edit/', views.book_update, name='book_update'),
]
