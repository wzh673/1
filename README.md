# WastelandGame — UE5 Third-Person Survival Combat Prototype

A C++ starter project for a third-person post-apocalyptic survival game.

## Included in this first milestone

- Third-person spring-arm camera
- WASD movement relative to camera direction
- Mouse camera control
- Jump and sprint
- Left-click hitscan weapon with range, damage and fire-rate settings
- Damage is applied through Unreal's standard point-damage system
- Debug tracer line for quick combat testing

## Requirements

- Unreal Engine 5.4 (the project descriptor currently targets 5.4)
- Visual Studio 2022 with the **Game development with C++** workload
- Windows 10/11

## Open and run

1. Download or clone this repository.
2. Right-click `WastelandGame.uproject` and choose **Generate Visual Studio project files**.
3. Open `WastelandGame.sln` and build the **Development Editor / Win64** target.
4. Open `WastelandGame.uproject` in Unreal Editor.
5. Create a level, add a PlayerStart, and press Play.

The default GameMode spawns `AWastelandCharacter`. The character currently uses the engine's default mannequin-less capsule until a skeletal mesh is assigned in a Blueprint child.

## Controls

| Input | Action |
|---|---|
| W / A / S / D | Move |
| Mouse | Look |
| Space | Jump |
| Left Shift | Sprint (hold) |
| Left Mouse Button | Fire |

## Add a damageable target

Place any Actor in the level that responds to Unreal damage events, or create a Blueprint Actor and implement **Event AnyDamage**. The weapon uses a visibility-channel line trace and calls ApplyPointDamage.

## Next recommended milestone

Create a Blueprint child of `AWastelandCharacter`, assign a humanoid skeletal mesh and animation Blueprint, then add an aim pose, weapon mesh, muzzle flash, impact VFX, reload/ammo state, health component, enemy AI and a wasteland test map.

## Notes

This is a source-code starter, not a packaged Windows build. Unreal Engine compiles the C++ module locally and generates the project solution.
