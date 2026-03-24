#include <cmath>
#include <memory>
#include <algorithm>
#include "rclcpp/rclcpp.hpp"
#include "ackermann_msgs/msg/ackermann_drive_stamped.hpp"
#include "nav_msgs/msg/odometry.hpp"
#include "sensor_msgs/msg/joint_state.hpp"
#include "geometry_msgs/msg/transform_stamped.hpp"
#include "tf2_ros/transform_broadcaster.h"

class AckermannSimNode : public rclcpp::Node
{
public:
  AckermannSimNode() : Node("ackermann_sim_node")
  {
    wheelbase_ = declare_parameter("wheelbase", 0.42);
    max_steering_ = declare_parameter("max_steering", 0.52);
    publish_tf_ = declare_parameter("publish_tf", true);
    x_ = declare_parameter("initial_x", 1.0);
    y_ = declare_parameter("initial_y", 1.0);
    yaw_ = declare_parameter("initial_yaw", 0.0);

    odom_pub_ = create_publisher<nav_msgs::msg::Odometry>("/odom", 10);
    joint_pub_ = create_publisher<sensor_msgs::msg::JointState>("/joint_states", 10);

    cmd_sub_ = create_subscription<ackermann_msgs::msg::AckermannDriveStamped>(
      "/cmd_ackermann", 10,
      std::bind(&AckermannSimNode::cmdCallback, this, std::placeholders::_1));

    tf_broadcaster_ = std::make_unique<tf2_ros::TransformBroadcaster>(*this);

    timer_ = create_wall_timer(
      std::chrono::milliseconds(20),
      std::bind(&AckermannSimNode::update, this));
  }

private:
  void cmdCallback(const ackermann_msgs::msg::AckermannDriveStamped::SharedPtr msg)
  {
    target_speed_ = msg->drive.speed;
    steering_ = std::max(-max_steering_, std::min(max_steering_, (double)msg->drive.steering_angle));
  }

  void update()
  {
    const double dt = 0.02;
    velocity_ += 2.5 * (target_speed_ - velocity_) * dt;
    x_ += velocity_ * std::cos(yaw_) * dt;
    y_ += velocity_ * std::sin(yaw_) * dt;
    yaw_ += (velocity_ / wheelbase_) * std::tan(steering_) * dt;
    publishOdometry();
    publishJointStates();
    if (publish_tf_) publishTransform();
  }

  void publishOdometry()
  {
    nav_msgs::msg::Odometry msg;
    msg.header.stamp = now();
    msg.header.frame_id = "odom";
    msg.child_frame_id = "base_link";
    msg.pose.pose.position.x = x_;
    msg.pose.pose.position.y = y_;
    double half = yaw_ * 0.5;
    msg.pose.pose.orientation.z = std::sin(half);
    msg.pose.pose.orientation.w = std::cos(half);
    msg.twist.twist.linear.x = velocity_;
    msg.twist.twist.angular.z = (velocity_ / wheelbase_) * std::tan(steering_);
    odom_pub_->publish(msg);
  }

  void publishTransform()
  {
    geometry_msgs::msg::TransformStamped tf;
    tf.header.stamp = now();
    tf.header.frame_id = "odom";
    tf.child_frame_id = "base_link";
    tf.transform.translation.x = x_;
    tf.transform.translation.y = y_;
    double half = yaw_ * 0.5;
    tf.transform.rotation.z = std::sin(half);
    tf.transform.rotation.w = std::cos(half);
    tf_broadcaster_->sendTransform(tf);
  }

  void publishJointStates()
  {
    sensor_msgs::msg::JointState js;
    js.header.stamp = now();
    js.name = {"front_left_steer_joint", "front_right_steer_joint"};
    js.position = {steering_, steering_};
    joint_pub_->publish(js);
  }

  rclcpp::Subscription<ackermann_msgs::msg::AckermannDriveStamped>::SharedPtr cmd_sub_;
  rclcpp::Publisher<nav_msgs::msg::Odometry>::SharedPtr odom_pub_;
  rclcpp::Publisher<sensor_msgs::msg::JointState>::SharedPtr joint_pub_;
  rclcpp::TimerBase::SharedPtr timer_;
  std::unique_ptr<tf2_ros::TransformBroadcaster> tf_broadcaster_;

  double wheelbase_{0.42}, max_steering_{0.52};
  bool publish_tf_{true};
  double x_{1.0}, y_{1.0}, yaw_{0.0};
  double steering_{0.0}, velocity_{0.0}, target_speed_{0.0};
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<AckermannSimNode>());
  rclcpp::shutdown();
  return 0;
}
