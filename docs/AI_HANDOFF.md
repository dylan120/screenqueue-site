# ScreenQueue Site AI 工作交接

> 更新时间：2026-08-12
> 正式项目：`sites/screenqueue-site`
> 分支：`feature/bootstrap-site`

## 本轮目标与实现

- 为 ScreenQueue App Store 发布准备独立、响应式、无 JavaScript 依赖的 `/`、`/privacy/`、`/support/`。
- 页面事实与 iPhone-only、系统截图限定、小批次人工复核、端侧 Vision、系统确认删除、Recently Deleted 恢复边界保持一致。
- 使用工作区规定的公开邮箱 `dylan120liu@gmail.com` 和网站版权标识 `© 2026 Dylan Liu`；未引入其它产品事实或外部素材。
- `scripts/validate_site.py` 检查必需页面、公开主体事实、隐私边界与占位／禁止陈述。

## 外部部署状态

- 正式 Public 仓库：`https://github.com/dylan120/screenqueue-site`；默认分支 `main`。
- PR：`https://github.com/dylan120/screenqueue-site/pull/1`；合并提交 `c568602b07750541256507d5faa1b7571d74732b`。
- GitHub Pages 使用 `main` 根目录的 legacy branch source，HTTPS 强制开启；2026-08-12 验证部署状态为 `built`。
- 匿名 HTTPS 验证均返回 200：
  - 产品页：`https://dylan120.github.io/screenqueue-site/`
  - 隐私页：`https://dylan120.github.io/screenqueue-site/privacy/`
  - 支持页：`https://dylan120.github.io/screenqueue-site/support/`

## 未覆盖风险

- 隐私政策按当前 P0 二进制事实准备，不替代适用法域的法律意见。
- 已完成公开源码凭据／私钥／本地绝对路径／占位文本扫描；未发现泄露，README 的 `localhost` 仅用于本地预览。
- 尚未完成多浏览器与真实移动设备的线上视觉人工验收。

## 建议 PR

- 标题：`feat: add ScreenQueue public support and privacy site`
- 说明：新增产品、隐私与支持静态页面及确定性校验，为 App Store Connect 提供公开 URL；不包含未经确认的法律声明。
