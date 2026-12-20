from django.db import models

from django.contrib.auth.models import User

class BlogPost(models.Model):
    BACKGROUND_CHOICES = [
        ('paper', '素纸'),
        ('sage', '青苔'),
        ('mist', '雾蓝'),
        ('peach', '柿染'),
        ('ink', '墨夜'),
    ]
    title=models.CharField(max_length=200)  #文章标题
    text=models.TextField() #文章正文内容
    background = models.CharField(
        max_length=20,
        choices=BACKGROUND_CHOICES,
        default='paper',
        verbose_name='背景预设',
        help_text='这篇文章在首页卡片和详情页使用的背景风格',
    )
    cover = models.ImageField(
        upload_to='covers/%Y/%m/',
        blank=True,
        default='',
        verbose_name='配图',
        help_text='可选，展示在首页卡片和文章详情页顶部',
    )
    date_added=models.DateTimeField(auto_now_add=True)  #初次添加时间
    owner=models.ForeignKey(User,on_delete=models.CASCADE)  #作者

    class Meta:
        ordering=['-date_added']    #默认排序方式：从新到旧

    def __str__(self):
        return f"{self.title} - {self.owner}"
        #字符串化时返回“标题 - 作者”的形式

class Profile(models.Model):
    user=models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='用户',
    )   #一对一，一个用户一个头像
    avatar=models.ImageField(
        upload_to='avatars/',
        blank=True,
        default='',
        verbose_name='头像',
        help_text='上传一张图片作为头像，不传则使用默认头像'
    )
    def __str__(self):
        return f'{self.user.username}的头像'