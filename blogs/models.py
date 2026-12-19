from django.db import models

from django.contrib.auth.models import User

class BlogPost(models.Model):
    title=models.CharField(max_length=200)  #文章标题
    text=models.TextField() #文章正文内容
    date_added=models.DateTimeField(auto_now_add=True)  #初次添加时间
    owner=models.ForeignKey(User,on_delete=models.CASCADE)  #作者

    class Meta:
        ordering=['-date_added']    #默认排序方式：从新到旧

    def __str__(self):
        return f"{self.title} - {self.owner}"
        #字符串化时返回“标题 - 作者”的形式

