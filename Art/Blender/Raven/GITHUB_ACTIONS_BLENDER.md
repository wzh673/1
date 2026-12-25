# GitHub Actions Blender 云端构建

此仓库已配置 `.github/workflows/blender-raven.yml`。

## 启动
- GitHub 仓库 → Actions → Build Raven Blender Assets → Run workflow。
- 修改 `Art/Blender/Raven/**` 并推送到 main 也会自动触发。

## 运行内容
1. 在 Ubuntu runner 安装发行版 Blender。
2. 执行 `build_raven_blender.py` 生成基础角色、Blend、FBX、GLB 和预览图。
3. 加载生成的 Blend，执行 `rig_and_export_raven.py` 创建原型骨架并导出骨骼 FBX。
4. 将生成文件作为 `raven-blender-build` artifact 保存 14 天。

## 查看结果
Actions → 对应运行记录 → Artifacts → 下载 `raven-blender-build`。

## 说明
- GitHub Actions 是临时云端构建机，不是持续运行的远程桌面。
- 此工作流目前验证脚本是否能在 Blender 后台模式执行；它不会自动证明角色已达到生产级拓扑、蒙皮或动画质量。
- 首次运行可能暴露 Blender 版本/API 或脚本问题。查看失败步骤日志，修复后重新运行。
- 产物保留在该次 Actions 运行的 artifact 中；不会自动提交二进制模型到 Git 仓库。
