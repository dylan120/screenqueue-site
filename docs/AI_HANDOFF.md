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

- 正式远端目标：`https://github.com/dylan120/screenqueue-site`。
- 尚未核对远端是否存在、仓库可见性、PR、Pages 或公开 URL；这些外部动作必须完成身份、历史、公开披露和授权门禁后执行。

## 未覆盖风险

- 隐私政策按当前 P0 二进制事实准备，不替代适用法域的法律意见。
- 尚未进行线上匿名 HTTPS、移动端／桌面端和公开源代码泄露验收。

## 建议 PR

- 标题：`feat: add ScreenQueue public support and privacy site`
- 说明：新增产品、隐私与支持静态页面及确定性校验，为 App Store Connect 提供公开 URL；不包含未经确认的法律声明。
