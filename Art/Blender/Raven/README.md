# 林鸦（Raven）Blender 角色建模

本目录包含根据角色三视图制作的程序化建模脚本。生成黄色兜帽外套、黑色战术服、交叉胸带、腰包、工装裤、护膝、战术靴、背包、黑发和黑金古刀。

## 运行
- Blender 3.6+（推荐 Blender 4.x / 5.x）
- 打开 Scripting 工作区，载入 `build_raven_blender.py`，点击 Run Script。
- 输出位于脚本同目录的 `Raven_Exports`：`.blend`、`.fbx`、`.glb` 和预览 PNG。
- 也可用命令行：`blender --background --python build_raven_blender.py`

## 当前阶段说明
这是可编辑的造型 blockout，不是最终高精度角色。还没有统一人体拓扑、UV、贴图、骨骼蒙皮或动画。初次 FBX 请按 Static Mesh 导入 UE5。后续用 Rigify 建立并绑定游戏骨架后再导出 Skeletal FBX。

## 开源学习参考
- MPFB / MakeHuman（人体基底、参数化人体、Rigify）：https://github.com/makehumancommunity/mpfb
- MPFB 脚本样例（创建人体、形体目标、绑定）：https://github.com/RubisetCie/blender-make-human/tree/master/script_samples
- Rigger（自动绑定、动作重定向、游戏引擎导出）：https://github.com/asu37/Rigger
- OpenSew 2（纸样、缝合、布料模拟）：https://github.com/MarcelloMorettoni/opensew-2

并入商业项目之前请逐一检查第三方项目与资源的 LICENSE、版本兼容性和资产来源。
