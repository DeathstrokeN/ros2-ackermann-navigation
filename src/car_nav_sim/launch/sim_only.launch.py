from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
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
        )
    ])
