from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    bringup_dir = FindPackageShare("car_nav_bringup")
    nav2_bringup_dir = FindPackageShare("nav2_bringup")
    map_yaml = PathJoinSubstitution([bringup_dir, "maps", "warehouse_map.yaml"])
    params_file = PathJoinSubstitution([bringup_dir, "config", "nav2_params.yaml"])

    return LaunchDescription([
        Node(
            package="car_nav_sim",
            executable="ackermann_sim_node",
            output="screen",
            parameters=[{
                "wheelbase": 0.42,
                "max_steering": 0.52,
                "initial_x": 1.0,
                "initial_y": 1.0,
                "initial_yaw": 0.0,
                "publish_tf": True,
            }]
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([PathJoinSubstitution([nav2_bringup_dir, "launch", "bringup_launch.py"])]),
            launch_arguments={"map": map_yaml, "params_file": params_file, "use_sim_time": "false"}.items()
        ),
        Node(package="rviz2", executable="rviz2", output="screen")
    ])
