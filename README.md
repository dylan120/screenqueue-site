# ScreenQueue Site

ScreenQueue 的零依赖静态产品、隐私和支持页面。

## 页面

- `/`：产品简介
- `/privacy/`：隐私政策
- `/support/`：支持与照片权限／删除恢复说明

## 本地预览与校验

```bash
python3 scripts/validate_site.py
python3 -m http.server 8080
```

打开 `http://localhost:8080/`。线上发布后必须匿名验证三个页面均通过 HTTPS 可访问。

## 部署

正式远端固定为 `https://github.com/dylan120/screenqueue-site`。站点通过独立分支和 PR 进入 `main`，再部署 GitHub Pages；不得直接推送产品代码到 `main`。
