from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm,AvatarForm
from .models import BlogPost,Profile

def home(request):  #首页的视图函数
    posts=BlogPost.objects.all()    #查询BlogPost下的全部文章记录
    return render(request,'blogs/home.html',{'posts':posts})

def post_detail(request,post_id):   #文章详情页的视图函数
    post=get_object_or_404(BlogPost,pk=post_id) #查找编号为post_id的文章记录
    paragraphs = []
    # paragraphs：保存“整理好的段落文字”的列表，稍后传给模板逐段显示。
    for line in post.text.splitlines():
        # post.text.splitlines()：把字符串按换行符拆成列表，每行都不带换行符；
        # line：循环变量，当前这一行的原始文字。
        line = line.strip()
        # str.strip()：去掉行首/行尾的空格、Tab 等，避免复制文本时带来的缩进空格干扰排版。
        if line:
            # if line：空行是假值，跳过；非空行才保留。
            paragraphs.append(line)
            # list.append(x)：把当前段落追加到 paragraphs 列表末尾。
    return render(request, 'blogs/post_detail.html', {
        'post': post,
        'paragraphs': paragraphs,
    })

@login_required #登录校验装饰器，已登录则执行函数
def post_new(request):
    if request.method=='POST':  #本次请求为提交博文
        form=BlogPostForm(request.POST,request.FILES)
        if form.is_valid(): #依据规则校验提交模型的字段
            post=form.save(commit=False)
            post.owner=request.user
            post.save()
            return redirect('blogs:post_detail',post_id=post.id)    #让浏览器定向到新提交的博文详情页
    else:
        form=BlogPostForm() #GET请求，即首次打开写文章页，生成空表单
    return render(request,'blogs/post_form.html',{'form':form,'page_title':'写新文章'})

@login_required
def post_edit(request,post_id): #编辑已有文章
    post=get_object_or_404(BlogPost,pk=post_id)
    if post.owner!=request.user:    #博文所有权检查
        raise PermissionDenied #不是当前用户的博文，拒绝编辑请求
    if request.method=='POST':
        form=BlogPostForm(request.POST,request.FILES,instance=post)   #把表单绑定到当前文章，save时会更新这一条博文而非新建
        if form.is_valid():
            form.save()
            return redirect('blogs:post_detail',post_id=post.id)
    else:
        form=BlogPostForm(instance=post)    #GET请求，预填表单，输入框里显示原博文标题与正文
    return render(request,'blogs/post_form.html',{
        'form':form,
        'post':post,
        'page_title':"编辑文章",
    })

@login_required
def profile(request):
    user_profile,_=Profile.objects.get_or_create(user=request.user)
    #查找该用户的Profile项，不存在则创建，并忽略“是否新建”
    if request.method=='POST':
        form=AvatarForm(request.POST,request.FILES,instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect('blogs:profile')
    else:
        form=AvatarForm(instance=user_profile)
    return render(request,'blogs/profile.html',{'form':form})