cmake_minimum_required(VERSION 3.8)
project(diff_drive_robot)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# ========================
# Dependencies
# ========================
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(Boost REQUIRED COMPONENTS system)

# ========================
# Executable
# ========================
add_executable(cmdvel_uart src/cmdvel_uart.cpp)

ament_target_dependencies(cmdvel_uart
  rclcpp
  geometry_msgs
)

target_link_libraries(cmdvel_uart Boost::system)

add_executable(imu src/imu.cpp)

ament_target_dependencies(imu
  rclcpp
  geometry_msgs
)
target_link_libraries(imu Boost::system)
# ========================
# Install executable
# ========================
install(TARGETS
  cmdvel_uart
  DESTINATION lib/${PROJECT_NAME}
)

install(TARGETS
  imu
  DESTINATION lib/${PROJECT_NAME}
)

# ========================
# Install resource files
# ========================
install(
  DIRECTORY launch urdf config worlds rviz
  DESTINATION share/${PROJECT_NAME}
)

# ========================
# Testing (optional)
# ========================
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()