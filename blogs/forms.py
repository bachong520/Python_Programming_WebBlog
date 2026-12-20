from django import forms
from .models import BlogPost,Profile

class BlogPostForm(forms.ModelForm):
    #“模型表单”类，根据Meta中的模型和字段，自动生成表单，提交后校验数据、保存回模型
    class Meta: #表单的内部配置类，决定基于哪个模型、暴露哪些字段
        model=BlogPost
        fields=['title','text','background','cover'] #用户可填写并修改的字段白名单
        labels={
            'title':'标题',
            'text':'正文',
            'background':'背景预设',
            'cover':'配图（可选）',
        }
        widgets={
            'title':forms.TextInput(attrs={'placeholder':'给文章起个标题','maxlength':200}),
            #标题的输入框
            'text':forms.Textarea(attrs={'rows':12,'placeholder':'写下今天的笔记/随笔/......'}),
            #正文的文本域，默认显示12行
            'cover':forms.ClearableFileInput(attrs={'accept':'image/*'}),
            #配图传输框
        }

class AvatarForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['avatar']
        labels={
            'avatar':'头像'
        }
        widgets={
            'avatar':forms.ClearableFileInput(attrs={'accept':'image/*'}),
        }