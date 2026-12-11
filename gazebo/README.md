# Gazebo — Standalone Demonstration

## Environment

- Windows with WSL2
- Ubuntu 22.04
- Gazebo Fortress 6.18.0
- ROS 2 Humble reported installed during the internship

## Start the standalone simulator

In Windows PowerShell:

```powershell
wsl -d Ubuntu-22.04
```

Inside Ubuntu, run the built-in shapes world:

```bash
cd ~
unset QT_QUICK_BACKEND
LIBGL_ALWAYS_SOFTWARE=1 ign gazebo shapes.sdf --render-engine ogre
```

Click Play to start the simulation. The recorded screenshot confirms the built-in world and entity tree rendered successfully. Slight flickering was reported. Use Ctrl+C in the launching terminal to stop the simulation.

## Four-terminal workflow (conceptual review)

The earlier Task 07 report describes four separate processes: the simulator, a communication bridge, an image-processing application and a graphical viewer. Each is normally associated with a separate terminal. The standalone shapes demonstration above needs only the simulator; it does not run the other processes or demonstrate detector integration.

The supplied expanded-world screenshots show a rendered scene and raw camera view. They do not establish annotated inference results, detection accuracy or system-level validation. Project-specific launch commands and executable integration assets are not included in this documentation package.

## Troubleshooting

The previous GUI crash occurred in Qt/OpenGL rendering. Removing `QT_QUICK_BACKEND=software` while retaining software OpenGL and Ogre resolved the standalone shapes display problem in the recorded session. Avoid reinstalling the simulator if the built-in demonstration already runs. Save any running work before restarting WSL.
