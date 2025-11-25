from django.urls import path
from .views import create_user,get_user,update_user,delete_user,createlogin_user,getlogin_user,updatelogin_user,deletelogin_user,signup_user
urlpatterns=[
path('post/',create_user,name='post'),
path('get/',get_user,name='get'),
path('update/<int:pk>/',update_user,name='update'),
path('delete/<int:pk>/',delete_user,name='delete'),
path('getlogin/',getlogin_user,name='getlog'),
path('postlogin/',createlogin_user,name='createlog'),
path('updatelogin/<int:pk>',updatelogin_user,name='updatelog'),
path('deletelogin/<int:pk>',deletelogin_user,name='deletelog'),
path('postsignup/', signup_user),
]


