// 首页背景偏好：保存在浏览器 localStorage，只影响当前浏览器，不会提交到服务器。
(function () {
    // 用 IIFE（立即执行函数）包住代码：定义后立即执行，内部变量不会污染全局作用域。
    const STORAGE_BG_KEY = 'blog.homeBg';
    const STORAGE_TEXTURE_KEY = 'blog.homeTexture';
    // const：声明不会重新赋值的常量；这里是 localStorage 中保存偏好用的键名。
    const VALID_BG = ['cream', 'sage', 'mist', 'peach', 'lilac', 'sand'];
    const VALID_TEXTURE = ['none', 'grain', 'dots', 'grid', 'lines', 'diagonal'];
    // 白名单：只接受合法的颜色/纹理代号，防止旧数据或乱填的值破坏页面。

    const body = document.body;
    // document.body：当前页面的 <body> 元素；通过它的 data-bg / data-texture 属性控制样式。
    const toggle = document.getElementById('bg-toggle');
    // document.getElementById(id)：按 id 查找页面元素，返回对应的元素对象。
    const panel = document.getElementById('bg-panel');
    const closeBtn = document.getElementById('bg-close');
    const resetBtn = document.getElementById('bg-reset');
    const swatches = document.querySelectorAll('.bg-swatch');
    // document.querySelectorAll(选择器)：按 CSS 选择器选出所有匹配元素，返回 NodeList 列表。
    const textureBtns = document.querySelectorAll('.bg-texture-btn');

    function applyBackground(bg) {
        // 把颜色代号写到 body 的 data-bg 属性上，如 <body data-bg="sage">；
        // CSS 里的 body.home[data-bg="sage"] 靠这个属性切换 --home-bg 颜色变量。
        if (VALID_BG.includes(bg)) {
            // Array.includes(值)：判断数组里是否包含该值，返回 true/false。
            body.dataset.bg = bg;
            // dataset：元素所有 data-* 属性的集合；dataset.bg 等价于 data-bg 属性。
        }
    }

    function applyTexture(texture) {
        if (VALID_TEXTURE.includes(texture)) {
            body.dataset.texture = texture;
        }
    }

    function markPressed(buttons, attr, value) {
        // 把“当前选中”的按钮标成 aria-pressed="true"，其余标成 "false"。
        // buttons：按钮列表；attr：从 dataset 中取哪个键（'bg' / 'texture'）；value：当前值。
        buttons.forEach(function (btn) {
            // NodeList.forEach(回调)：对每个按钮执行一次回调；btn 是当前按钮元素。
            btn.setAttribute('aria-pressed', String(btn.dataset[attr] === value));
            // setAttribute(名, 值)：设置元素属性；String(...) 把布尔值转成 'true'/'false'。
        });
    }

    // 页面打开时，先从 localStorage 恢复上次选择；没有就使用默认值。
    const savedBg = localStorage.getItem(STORAGE_BG_KEY) || 'cream';
    // localStorage.getItem(键)：读取本地存储；没存过返回 null，|| 后接默认值 'cream'。
    const savedTexture = localStorage.getItem(STORAGE_TEXTURE_KEY) || 'none';
    applyBackground(savedBg);
    applyTexture(savedTexture);
    markPressed(swatches, 'bg', savedBg);
    markPressed(textureBtns, 'texture', savedTexture);

    // 1) 点击“换背景”按钮：打开或收起面板
    toggle.addEventListener('click', function () {
        // addEventListener('click', 回调)：绑定点击事件，用户点击时执行回调。
        const willOpen = panel.hidden;
        // panel.hidden：面板当前是否隐藏（true 隐藏）；这是点击后是否展开的目标状态。
        panel.hidden = !willOpen;
        toggle.setAttribute('aria-expanded', String(willOpen));
        // aria-expanded 同步按钮的展开状态，供读屏软件识别。
    });

    // 2) 点击 × 收起面板
    closeBtn.addEventListener('click', function () {
        panel.hidden = true;
        toggle.setAttribute('aria-expanded', 'false');
    });

    // 3) 点击颜色色块：应用颜色并保存
    swatches.forEach(function (btn) {
        btn.addEventListener('click', function () {
            const bg = btn.dataset.bg;
            // btn.dataset.bg：读取该按钮的 data-bg 值，也就是颜色代号。
            applyBackground(bg);
            markPressed(swatches, 'bg', bg);
            localStorage.setItem(STORAGE_BG_KEY, bg);
            // localStorage.setItem(键, 值)：保存到浏览器，下次打开还能恢复。
        });
    });

    // 4) 点击纹理按钮：应用纹理并保存
    textureBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
            const texture = btn.dataset.texture;
            applyTexture(texture);
            markPressed(textureBtns, 'texture', texture);
            localStorage.setItem(STORAGE_TEXTURE_KEY, texture);
        });
    });

    // 5) 恢复默认
    resetBtn.addEventListener('click', function () {
        localStorage.removeItem(STORAGE_BG_KEY);
        // localStorage.removeItem(键)：删除保存值，下次打开回到默认。
        localStorage.removeItem(STORAGE_TEXTURE_KEY);
        applyBackground('cream');
        applyTexture('none');
        markPressed(swatches, 'bg', 'cream');
        markPressed(textureBtns, 'texture', 'none');
    });
})();