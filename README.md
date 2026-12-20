# Django 个人博客（Blog）

Python 程序设计 Project 3 的个人博客项目：访客不用登录就能阅读全部文章，登录用户可以发布文章，每篇文章只有作者本人可以编辑。

- 项目名：`Blog`
- 应用名：`blogs`
- 数据模型：`BlogPost`（文章）、`Profile`（用户头像）
- 展示名：`Bachong520`

## 功能概览

- **公开首页**（`/`）：作者自我介绍；按创建时间从新到旧列出全部文章，显示标题、日期、作者及作者头像、摘要以及文章配图（如有），可点击进入详情。首页右下角提供“🎨 换背景”按钮。
- **文章详情**（`/post/<id>/`）：显示标题、日期、作者、可选配图和完整正文；正文按行分段并首行缩进；文章不存在时返回 404。
- **首页背景切换**：可切换 6 种底色（米白、浅苔、雾蓝、杏桃、藕紫、沙色）和 6 种纹理（无纹理、纸纹、波点、方格、横线、斜纹），也可一键恢复默认；偏好保存在浏览器 `localStorage`，只影响当前浏览器，不需要登录，也不写入数据库。
- **文章背景预设**：写新文章或编辑文章时可为每篇文章选择 5 种预设（素纸、青苔、雾蓝、柿染、墨夜），应用到首页卡片和详情页；默认“素纸”。
- **文章配图**：写新文章或编辑文章时可选择上传一张图片，显示在首页卡片顶部和详情页标题下方；不选配图也能正常保存，编辑时可勾选清除已有配图。
- **登录与退出**：使用 Django 内置认证视图；登录页为 `/login/`，退出为带 CSRF 令牌的 POST 请求。
- **写新文章**（`/post/new/`）：必须登录；表单填写标题、正文、背景预设，可选上传配图，保存时由服务器把 `owner` 设为当前登录用户，首页文章数 +1。
- **编辑文章**（`/post/<id>/edit/`）：必须登录且必须是文章作者；表单预填原有内容，保存时只更新同一篇文章；其他账号访问返回 403。
- **用户头像**（`/profile/`）：登录后点击导航栏的用户名/头像进入头像页，可上传或更换头像；首页文章卡片和详情页的作者名旁也会显示作者头像。未设置头像或勾选“清除”保存时显示内置默认头像（`blogs/static/blogs/default-avatar.svg`）；头像文件保存到 `media/avatars/`，不随仓库提交。
- **Django Admin 后台**（`/admin/`）：使用超级用户管理文章和用户。

## 技术栈

| 组件 | 版本 / 说明 |
|---|---|
| Python | 3.12.10（本项目测试环境；Django 5.2 支持 Python 3.10–3.13） |
| Django | 5.2.20 |
| Pillow | 13.0.0（`ImageField` 校验上传图片所需） |
| 数据库 | SQLite（Django 默认配置，数据库文件为 `db.sqlite3`） |
| 前端 | Django 模板 + 一个 CSS 文件 + 原生 JS（首页背景切换），不需要 Node.js 构建 |
| 操作系统 | Windows PowerShell（已测试）；下方也给出 macOS/Linux 命令 |

依赖清单见 `requirements.txt`：

```text
asgiref==3.14.0
Django==5.2.20
pillow==13.0.0
sqlparse==0.6.1
tzdata==2026.6
```

## 目录结构

```text
Blog/
├─ manage.py
├─ requirements.txt
├─ README.md
├─ .gitignore
├─ Blog/                  # Django 项目配置
│  ├─ settings.py         # 应用、模板、静态文件、媒体文件、登录跳转等配置
│  ├─ urls.py             # 总路由：admin + blogs 应用 + DEBUG 下的媒体文件路由
│  ├─ asgi.py
│  └─ wsgi.py
└─ blogs/                 # 博客应用
   ├─ models.py           # BlogPost、Profile 模型（背景预设、配图、头像字段）
   ├─ forms.py            # BlogPostForm、AvatarForm
   ├─ views.py            # 首页、详情、发文、编辑、头像页视图
   ├─ urls.py             # 应用路由
   ├─ admin.py            # Admin 注册 BlogPost 与 Profile
   ├─ migrations/         # 数据库迁移（0001 ~ 0004，0004 为 Profile）
   ├─ static/blogs/       # style.css、js/home-bg.js、default-avatar.svg
   ├─ templatetags/       # blog_tags.py（avatar_url 头像标签）
   └─ templates/blogs/    # base / home / post_detail / post_form / login / profile
```

`.venv/`（虚拟环境）、`db.sqlite3`（本地数据库）和 `media/`（用户上传的配图与头像）已被 `.gitignore` 忽略，不会提交到仓库；`media/` 目录不需要手动创建，首次上传配图或头像时会自动生成。

## 快速开始

### 1. 获取代码

```powershell
git clone https://github.com/bachong520/Python_Programming_WebBlog.git
cd Blog
```

### 2. 创建并激活虚拟环境

Windows PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

如果提示“无法加载文件……禁止运行脚本”，先执行一次下面这行，再重新激活（只对当前终端生效）：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

macOS / Linux：

```bash
python3 -m venv .venv
source .venv/bin/activate
```

> 注意：本机 `py` 命令默认可能指向 Python 3.14，本项目请统一使用 `python`（3.12.x）。激活成功后命令行前会出现 `(.venv)`。

### 3. 安装依赖

```powershell
python -m pip install -r requirements.txt
```

如果直连下载慢，可以临时使用清华镜像：

```powershell
python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

可选的版本确认：

```powershell
python --version
python -m django --version
```

### 4. 初始化数据库

```powershell
python manage.py migrate
```

仓库已经包含 `blogs/migrations/` 下的四个迁移文件（`0001_initial.py`、`0002_blogpost_background.py`、`0003_blogpost_cover.py`、`0004_profile.py`），首次运行只需 `migrate`；以后修改了模型，再执行：

```powershell
python manage.py makemigrations blogs
python manage.py migrate
```

### 5. 创建超级用户

```powershell
python manage.py createsuperuser
```

按提示设置用户名、邮箱（可留空）和密码（输入时屏幕不显示字符，属正常现象）。这个账号用于登录 `/admin/` 管理后台。

### 6. 准备演示数据

“两篇短文 + 两个普通账号”是作业验收所需的演示数据，可以用 Admin 后台准备：

1. 启动服务器：`python manage.py runserver`；
2. 浏览器打开 <http://127.0.0.1:8000/admin/>，用超级用户登录；
3. 左侧进入 **Blogs → Blog posts → Add（增加）**，填写 Title（标题）和 Text（正文），按需选择“背景预设”、上传“配图”（两者均可留空），Owner（作者）选择你的超级用户，保存；重复一次，共录入**两篇短文**；
4. 左侧进入 **身份验证和授权 → 用户 → 增加用户**，创建两个普通账号，例如 `TestUser01` 和 `TestUser02`，设置密码；**不要勾选** Staff status 和 Superuser status。如果页面出现“基于密码的认证 / Password-based authentication”单选项，保持默认的“启用”并填写密码即可；
5. 完成后回到博客前台，用 `TestUser01` / `TestUser02` 在 `/login/` 登录测试（普通账号不需要任何权限）；也可以顺便测试首页换背景、写文章时选择背景预设和上传配图；
6. （可选）用普通账号登录后访问 `http://127.0.0.1:8000/profile/`，上传一张头像图片测试展示效果；`Profile` 记录会在首次访问头像页时自动创建，不需要在后台手动添加。

> `date_added` 由模型自动填写，后台不需要手动填；本地数据库和 `media/` 下的配图、头像都不随仓库提交，新克隆的仓库需要按上面步骤重新准备演示数据。

### 7. 启动项目

```powershell
python manage.py runserver
```

浏览器访问 <http://127.0.0.1:8000/>。如果 8000 端口被占用，可改用：

```powershell
python manage.py runserver 8001
```

然后访问 <http://127.0.0.1:8001/>。终端按 `Ctrl + C` 停止服务器。

## 页面与路由

| 路径 | 视图 | 登录要求 | 说明 |
|---|---|---|---|
| `/` | `home` | 否 | 首页：自我介绍 + 按日期倒序的全部文章 |
| `/post/<int:post_id>/` | `post_detail` | 否 | 文章详情；编号不存在返回 404 |
| `/post/new/` | `post_new` | 是 | 写新文章；未登录会跳到 `/login/?next=...` |
| `/post/<int:post_id>/edit/` | `post_edit` | 是，且必须为作者 | 编辑文章；非作者返回 403 |
| `/login/` | `LoginView` | 否 | 登录页，支持 `next` 登录后返回原页面 |
| `/logout/` | `LogoutView` | 是 | 退出登录，只接受 POST 请求 |
| `/profile/` | `profile` | 是 | 当前登录用户的头像上传、更换与清除；未登录会跳到登录页 |
| `/admin/` | Django Admin | 超级用户 | 管理文章和用户 |
| `/media/...` | `static()`（仅 `DEBUG=True` 时自动添加） | 否 | 访问用户上传的配图与头像（`/media/covers/...`、`/media/avatars/...`）；生产环境需另行配置媒体文件服务 |

## 权限演示步骤（对应作业验收表）

1. **访客**：不登录，直接打开首页和任意文章详情，应能正常阅读；导航栏只显示“登录”。
2. **访客尝试发文/编辑**：在地址栏直接访问 `/post/new/` 或 `/post/<某篇文章id>/edit/`，应被重定向到登录页（地址中带 `?next=...`）。
3. **TestUser01 发文**：用 `TestUser01` 登录，点导航“写文章”，填写标题和正文（可选择背景预设，并可选上传一张配图）后保存；应跳到新文章详情页，首页文章总数 +1，新文章作者显示为 `TestUser01`。
4. **TestUser01 编辑自己的文章**：打开自己文章详情，能看到“编辑这篇文章”；点进去表单已预填原标题、正文和背景预设，已有配图会显示当前文件并提供清除选项；修改标题（或背景预设、配图）保存后，同一篇文章更新为新内容，文章总数不变，作者和创建日期不变。
5. **TestUser02 尝试编辑他人文章**：用无痕窗口（或另一个浏览器）以 `TestUser02` 登录；打开 `TestUser01` 的文章详情，不应看到“编辑这篇文章”按钮；再手动访问 `/post/<TestUser01文章id>/edit/`，应返回 **403 Forbidden**，文章内容没有被改动。
6. **头像自测**：用 `TestUser01` 登录后点击导航栏的用户名/头像进入 `/profile/`，选择图片并保存；导航栏、首页文章卡片和详情页的作者名旁应显示该头像。用 `TestUser02` 登录应看到自己的默认头像，两者互不影响。勾选“清除”再保存会恢复默认头像；未登录访问 `/profile/` 应被重定向到登录页。

> 演示权限时请用博客前台的两个普通账号，不要用 `/admin/` 判断权限：Admin 是 Django 管理员入口，不受前台 `post_edit` 视图的 owner 检查限制。

## 关键实现说明

- **模型字段**：`title`（`CharField(max_length=200)`）、`text`（`TextField`）、`background`（`CharField(max_length=20, choices=BACKGROUND_CHOICES, default='paper')`，选项为 `paper/素纸`、`sage/青苔`、`mist/雾蓝`、`peach/柿染`、`ink/墨夜`）、`cover`（`ImageField(upload_to='covers/%Y/%m/', blank=True, default='')`，可选配图）、`date_added`（`DateTimeField(auto_now_add=True)`，只在首次创建时写入）、`owner`（`ForeignKey(User, on_delete=models.CASCADE)`）。`Meta.ordering = ['-date_added']`，所以 `BlogPost.objects.all()` 默认就是新文章在前。
- **表单白名单**：`BlogPostForm.Meta.fields = ['title', 'text', 'background', 'cover']`，故意不包含 `owner` 和 `date_added`，防止浏览器伪造作者或创建时间。
- **新建文章**：`@login_required` 保护视图；表单用 `BlogPostForm(request.POST, request.FILES)` 接收文本字段和上传文件；`form.save(commit=False)` 生成对象后，由服务端执行 `post.owner = request.user` 再保存。
- **编辑文章**：`@login_required` 保护视图；在**处理表单之前**先执行 `if post.owner != request.user: raise PermissionDenied`，因此非作者即使发 POST 也会在保存前被 403 拦截；表单用 `BlogPostForm(request.POST, request.FILES, instance=post)` 预填并更新同一条记录。
- **文件上传**：新建/编辑共用模板中的表单必须带 `enctype="multipart/form-data"`，否则浏览器只发送文本字段，`request.FILES` 为空，配图会在不报错的情况下丢失（因为 `cover` 是可选的）；首页和详情页用 `{% if post.cover %}` 判断后再显示 `post.cover.url`。
- **媒体文件服务**：`settings.py` 中 `MEDIA_URL = '/media/'`、`MEDIA_ROOT = BASE_DIR / 'media'`；`Blog/urls.py` 在 `DEBUG=True` 时用 `static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)` 提供图片访问，因此本地开发时上传后可通过 `/media/covers/年/月/文件名` 或 `/media/avatars/文件名` 打开图片。生产环境需另行配置；上传目录 `media/` 已被 `.gitignore` 忽略。
- **用户头像模型**：`Profile` 通过 `user = OneToOneField(User, on_delete=models.CASCADE, related_name='profile')` 与用户一对一，`avatar = ImageField(upload_to='avatars/', blank=True, default='')`；`/profile/` 视图用 `Profile.objects.get_or_create(user=request.user)` 在首次访问时按需创建记录，因此已有用户不需要手动创建 `Profile`。
- **头像上传与清除**：`AvatarForm` 是 `Profile` 的 `ModelForm`，字段白名单只有 `['avatar']`、中文标签为“头像”；`profile` 视图加 `@login_required`，POST 时用 `AvatarForm(request.POST, request.FILES, instance=user_profile)` 接收文件，保存后 `redirect('blogs:profile')`。页面表单必须带 `enctype="multipart/form-data"`；`ClearableFileInput` 的“目前/修改/清除”控件中，勾选“清除”并保存会把头像字段清空、回落到默认头像，同时勾选“清除”又选择新文件会触发 Django 的表单校验错误（二者只能选其一）。上传文件保存到 `media/avatars/`，替换或清除头像不会自动删除磁盘上的旧文件。
- **默认头像与模板标签**：`blogs/templatetags/blog_tags.py` 通过 `@register.simple_tag` 定义 `avatar_url(user)`：未登录、没有 `Profile` 或头像为空时返回 `static('blogs/default-avatar.svg')`，否则返回 `profile.avatar.url`。导航栏（`base.html`）、首页文章卡片（`home.html`）和详情页作者信息（`post_detail.html`）使用 `{% avatar_url ... %}` 显示头像；对应模板需要加载 `blog_tags` 标签库（`base.html`、`home.html` 同时加载 `static`）。`Profile` 也已在 Admin 中注册，可在后台查看或修改。
- **首页背景切换**：由 `blogs/static/blogs/js/home-bg.js` 实现；脚本从 `localStorage` 读取 `blog.homeBg`、`blog.homeTexture`（默认 `cream`、`none`），更新首页 `<body>` 的 `data-bg`、`data-texture` 属性，CSS 通过 `body.home[data-bg=...]` 和 `body.home[data-texture=...]` 切换底色与纹理；“恢复默认”会删除这两个存储键。
- **文章背景预设**：首页卡片和详情页分别输出 `post-theme-{{ post.background }}` 类名，CSS 中对应的 `.post-theme-paper/sage/mist/peach/ink` 通过 `--post-bg`、`--post-text` 等变量控制文章卡片和正文区域的配色与纹理。
- **正文首行缩进**：`post_detail` 视图把 `post.text` 按行拆分并去掉空行，生成 `paragraphs` 列表；模板逐段输出 `<p>`，再由 `.post-body p { text-indent: 2em; }` 实现首行缩进。
- **只读公开页**：`home` 和 `post_detail` 不加登录限制；`get_object_or_404` 处理不存在的文章编号。
- **安全基础**：所有 POST 表单带 `{% csrf_token %}`；退出用 POST 表单提交；模板变量默认自动转义；`owner` 由服务端设置。
- **登录配置**：`LOGIN_URL = 'blogs:login'`、`LOGIN_REDIRECT_URL = 'blogs:home'`、`LOGOUT_REDIRECT_URL = 'blogs:home'`。

## 自检命令

```powershell
python manage.py check
python manage.py showmigrations blogs
```

`check` 应输出 `System check identified no issues (0 silenced).`；`showmigrations blogs` 应显示 `[X] 0001_initial`、`[X] 0002_blogpost_background`、`[X] 0003_blogpost_cover`、`[X] 0004_profile`。如果有迁移显示为 `[ ]`，先执行 `python manage.py migrate`。

## 版本说明

- 当前版本：v1.2（在 v1.1 的公开首页与详情、登录/退出、发文、编辑、作者权限控制、Admin 后台、首页背景切换、文章背景预设、正文首行缩进、文章可选配图之外，新增用户头像：`Profile` 模型、`/profile/` 头像页、可清除上传、默认头像与 `avatar_url` 模板标签、`0004_profile` 迁移）。
- 本地开发配置使用 `DEBUG = True`，仅用于课程本地验收；如部署到公网需要另行设置 `DEBUG`、`ALLOWED_HOSTS` 等。
- 实验报告中的“提交版本”请记录本仓库提交时的 commit，可用 `git log -1 --oneline` 查看。
