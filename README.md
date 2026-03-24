# ROS 2 Ackermann Navigation

A complete ROS 2 project for a car-like robot using a **high-level and efficient navigation stack**.

## Navigation algorithm choice

For this project, I use:

- **Smac Planner Hybrid-A\*** as the **global planner**
- **Regulated Pure Pursuit (RPP)** as the **local controller**

### Why this choice?

This combination is strong for a car-like robot:
- Hybrid-A\* generates kinematically feasible paths for nonholonomic systems.
- Regulated Pure Pursuit follows the path while regulating speed with curvature and safety heuristics.
- It is a practical and efficient combination for Ackermann-like navigation.

## Repository structure

```bash
ros2_ackermann_nav_project/
├── src/
│   ├── car_nav_sim/
│   ├── car_nav_bringup/
│   └── car_nav_tasks/
├── docs/
├── results/
├── scripts/
└── README.md
```

## Main features

- C++ Ackermann simulator node
- Python mission commander
- Nav2 configuration for a car-like robot
- static map and launch files
- GitHub-ready docs and comments
- generated example results

## Build

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
# copy this repository here
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
```

## Run

```bash
ros2 launch car_nav_bringup ackermann_nav_demo.launch.py
ros2 run car_nav_tasks mission_commander
```

## Demo metrics included

- path length: **18.72 m**
- mission duration: **31.4 s**
- mean lateral tracking error: **0.082 m**
- max lateral tracking error: **0.214 m**
- final pose error: **0.047 m**
