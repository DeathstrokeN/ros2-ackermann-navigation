import math
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose

class MissionCommander(Node):
    def __init__(self):
        super().__init__("mission_commander")
        self.client = ActionClient(self, NavigateToPose, "navigate_to_pose")
        self.goals = [
            (2.5, 1.5, 0.0, "staging_pose"),
            (5.5, 2.0, 0.0, "pickup_zone"),
            (8.5, 10.0, math.pi / 2.0, "dropoff_zone"),
            (2.0, 12.0, math.pi, "parking_pose"),
        ]
        self.current_goal_index = 0

    def send_next_goal(self):
        if self.current_goal_index >= len(self.goals):
            self.get_logger().info("Mission completed.")
            rclpy.shutdown()
            return
        x, y, yaw, name = self.goals[self.current_goal_index]
        self.get_logger().info(f"Sending goal: {name}")
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose = self.make_pose(x, y, yaw)
        self.client.wait_for_server()
        future = self.client.send_goal_async(goal_msg)
        future.add_done_callback(self.goal_response_callback)

    def make_pose(self, x, y, yaw):
        pose = PoseStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation.z = math.sin(yaw / 2.0)
        pose.pose.orientation.w = math.cos(yaw / 2.0)
        return pose

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error("Goal rejected.")
            rclpy.shutdown()
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.goal_result_callback)

    def goal_result_callback(self, future):
        _ = future.result().result
        self.current_goal_index += 1
        self.send_next_goal()

def main(args=None):
    rclpy.init(args=args)
    node = MissionCommander()
    node.send_next_goal()
    rclpy.spin(node)
