from django.contrib import admin

from .models import BlogPost

class BlogPostAdmin(admin.ModelAdmin):
    list_display=('title','owner','background','date_added') #后台展示配置

admin.site.register(BlogPost,BlogPostAdmin) #注册BlogPost到后台
