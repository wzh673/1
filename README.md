# WastelandGame — UE5 Third-Person Survival Combat Prototype

UE5.4 C++ starter for a third-person post-apocalyptic survival game.

## Current gameplay code
- Third-person spring-arm camera and camera-relative WASD movement
- Mouse look, jump and sprint
- Hold right mouse button to aim: tighter camera and slower movement
- Left mouse button fires a camera-directed hitscan shot
- Magazine / reserve ammunition (30 / 90 by default)
- R reloads over a configurable reload duration
- Configurable damage, range, fire interval, magazine size and reload duration
- Standard Unreal point damage is applied to hit actors

## Controls
| Input | Action |
|---|---|
| W / A / S / D | Move |
| Mouse | Look |
| Space | Jump |
| Left Shift | Sprint |
| Right Mouse Button (hold) | Aim |
| Left Mouse Button | Fire |
| R | Reload |

## Build
- Unreal Engine 5.4
- Visual Studio 2022 with the **Game development with C++** workload
1. Clone this repository.
2. Right-click `WastelandGame.uproject` and generate Visual Studio project files.
3. Build `Development Editor / Win64`.
4. Open the project, create a level, place a PlayerStart and press Play.

The default GameMode spawns the C++ character. It still needs a skeletal mesh / animation Blueprint assigned in a Blueprint child to display the illustrated survivor model.

## Next milestone
Import a licensed humanoid skeletal mesh, retarget locomotion / rifle animations, attach weapon meshes to sockets, then add player health, enemy AI, HUD and a playable wasteland blockout.

This repository contains source and configuration, not a precompiled game build. It has not yet been compiled in Unreal Editor in this environment.
