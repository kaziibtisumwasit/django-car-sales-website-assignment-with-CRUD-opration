from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.userRegister,name='register'),
    path('login',views.UserLogin.as_view(),name='login'),
    path('logout/',views.userLogout,name='logout'),
    path('user_profile/',views.userProfile,name='profile'),
    path('edit_profile/',views.editProfile,name='editprofile'),

    # path('delete_account/<int : id>',views.deleteAccount,name='deleteaccount')
]
