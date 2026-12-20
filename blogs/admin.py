from django.contrib import admin

from .models import BlogPost,Profile

class BlogPostAdmin(admin.ModelAdmin):
    list_display=('title','owner','background','date_added') #后台展示配置

class ProfileAdmin(admin.ModelAdmin):
    list_display=('user','avatar')

admin.site.register(BlogPost,BlogPostAdmin) #注册BlogPost到后台
admin.site.register(Profile,ProfileAdmin)   #头像等文件也注册到后台