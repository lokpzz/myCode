# 七周复习计划与学习管理

## 本地使用

直接打开 `study-plan.html` 即可使用，不需要服务器。学习状态先写入浏览器 `localStorage`，同时写入 IndexedDB 缓存和待同步队列。未登录时页面明确处于本地模式，数据不会自动跨设备同步。

主页站内入口已经把“相册”卡片替换为“学习计划”，点击后打开 `study-plan.html`。部署到 GitHub Pages 时，保持该文件位于站点根目录即可。

## Supabase 跨设备同步（可选）

1. 在 Supabase 创建项目。
2. 打开 SQL Editor，运行 `supabase/study-data.sql`。脚本建立个人数据表、同步幂等记录表、RLS 策略和乐观并发 RPC。
3. 在网页“账号与同步”中填写 Project URL 和 **Publishable Key**（`sb_publishable_...`），保存后注册或登录。每台设备需要设置同一项目的 URL 和 Publishable Key，再登录同一账号。
4. 如果启用了邮箱验证，在 Supabase Auth URL Configuration 中把 `https://lokpzz.github.io/study-plan.html` 加入允许的 Redirect URLs，并设置合适的 Site URL。
5. 网页上线后，在线修改自动入队并同步；断网时先本地保存，联网后自动重试。也可点“立即同步”。

前端只接受 Supabase Publishable Key；不要把 Service Role Key、Secret Key、GitHub PAT 放入网页。RLS 限制用户只能访问 `auth.uid()` 对应的行。

冲突时不会静默覆盖：本地副本和云端副本都会保留，并提供“保留本地并覆盖云端”或“改用云端版本”两个明确选项。退出登录不删除本地数据或云端数据。

## 数据备份

“数据备份与恢复”可以导出版本化 JSON，覆盖七周任务、周安排、开始日期和锁定状态、知识掌握、复习队列与历史、每日记录、收藏、草稿和日历设置。导入先校验格式，并要求确认；解析或校验失败不会改动当前数据。

## 云端表结构

`study_data` 每个用户一行，以 `user_id` 为主键保存版本化 JSONB。`study_sync_operations` 记录 RPC 操作 ID 和成功结果，用于重复提交幂等。两表都启用 RLS；前端无服务角色权限。

