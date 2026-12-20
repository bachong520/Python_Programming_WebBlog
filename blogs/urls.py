from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

app_name='blogs'

urlpatterns=[   #路径匹配路由表
    path('',views.home,name='home'),    #首页路径
    path('post/new/',views.post_new,name='post_new'),
    path('post/<int:post_id>/',views.post_detail,name='post_detail'),   #博文详情页路径
    path('post/<int:post_id>/edit/',views.post_edit,name='post_edit'),
    path('login/',auth_views.LoginView.as_view(template_name='blogs/login.html'),name='login'), #调用Django内置登录页
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),  #调用内置退出页
    path('profile/',views.profile,name='profile'),
]