cmake_minimum_required(VERSION 3.8)
project(car_nav_sim)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(tf2 REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(ackermann_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)

add_executable(ackermann_sim_node src/ackermann_sim_node.cpp)
ament_target_dependencies(ackermann_sim_node
  rclcpp nav_msgs geometry_msgs tf2 tf2_ros ackermann_msgs sensor_msgs
)

install(TARGETS ackermann_sim_node DESTINATION lib/${PROJECT_NAME})
install(DIRECTORY launch DESTINATION share/${PROJECT_NAME})

ament_package()
