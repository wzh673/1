# 林鸦 Rigging 阶段（Blender → Unreal Engine 5）

## 执行顺序
1. 在 Blender 运行 `build_raven_blender.py`。
2. 打开生成的 `Raven_Character_Blockout.blend`。
3. 在 Scripting 工作区运行 `rig_and_export_raven.py`。
4. 脚本生成 `Raven_Exports/Raven_Rigged_Blockout.blend` 与 `Raven_Rigged_Blockout.fbx`。

## 当前骨架
- root / pelvis / spine_01 / spine_02 / neck / head
- clavicle / upperarm / lowerarm / hand（左右）
- thigh / calf / foot（左右）

此版本将每个造型零件以 100% 顶点组权重绑定到最接近的骨骼。它能验证 UE5 Skeletal Mesh 导入、骨架层级和基础部件跟随，但关节不会像真正连续蒙皮那样自然弯曲。请勿把它当成最终动画角色。

## UE5 导入
- Content Browser → Import → 选择 `Raven_Rigged_Blockout.fbx`
- 首次导入勾选 Skeletal Mesh；Skeleton 选择 None 创建新骨架。
- 导入后检查角色朝向、身高、骨骼层级和材质槽。
- 之后再导入动画或制作 Animation Blueprint。

## 下一步的生产级升级
1. 将身体做成连续、拓扑干净的网格，服装作为独立但可蒙皮的网格。
2. 在 Blender 中启用 Rigify 或安装 Rigger，拟合人体 metarig 并生成控制骨架。
3. Automatic Weights 后检查肩、肘、髋、膝变形，手工修权重。
4. 用 UE mannequin / Mixamo 动作重定向，制作 Idle、Walk、Run、Jump、Aim、Katana Attack。
5. FBX 导出只保留 deform 骨骼，按 Unreal 骨架命名规范导出。

## 学习依据
- Blender Rigify 官方手册：先添加 metarig、调整骨骼、Generate Rig，再把几何绑定到生成的 rig。https://docs.blender.org/manual/en/5.3/addons/rigify/basics.html
- Rigger（GPL-3.0+）：Blender 4.2+ 自动拟合、蒙皮、动作重定向、Unreal 游戏骨架导出。https://github.com/asu37/Rigger
- MCP Blender rigging guide：应用变换、清理重复点、A/T Pose、自动权重及失败排查。https://github.com/ahujasid/mcp-for-blender/blob/main/src/blender_mcp/guides/rigging.md

注意：自动权重需要良好网格拓扑。当前程序化拼装模型是 blockout，所以此脚本选择稳定的刚性部件绑定作为第一步。后续必须升级连续网格与权重。
