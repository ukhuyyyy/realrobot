import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, GroupAction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node

from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    package_name = 'diff_drive_robot'

    # ======================
    # Launch Config
    # ======================
    use_rviz = LaunchConfiguration('rviz')

    declare_rviz = DeclareLaunchArgument(
        'rviz',
        default_value='true',
        description='Run RViz'
    )

    # ======================
    # Robot State Publisher
    # ======================
    urdf_path = os.path.join(
        get_package_share_directory(package_name),
        'urdf',
        'robot.urdf'
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[
            {'robot_description': open(urdf_path).read()},
            {'use_sim_time': False}
        ],
        output='screen'
    )

    # ======================
    # STM32 DRIVER NODE
    # ======================
    stm32_driver = Node(
    package='diff_drive_robot',
    executable='cmdvel_uart',
    name='cmdvel_uart',
    output='screen'
    )
    # ======================
    # IMU NODE
    # ======================
    imu_node = Node(
        package='diff_drive_robot',     
        executable='imu',
        name='imu',
        output='screen',
        parameters=[
            {'use_sim_time': False}
        ]
    )

    # ======================
    # EKF (robot_localization)
    # ======================
    ekf_config = os.path.join(
        get_package_share_directory(package_name),
        'config',
        'ekf.yaml'
    )

    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[
            ekf_config,
            {'use_sim_time': False}
        ]
    )

    # ======================
    # RVIZ
    # ======================
    rviz_config = os.path.join(
        get_package_share_directory(package_name),
        'rviz',
        'bot.rviz'
    )

    rviz_node = GroupAction(
        condition=IfCondition(use_rviz),
        actions=[
            Node(
                package='rviz2',
                executable='rviz2',
                arguments=['-d', rviz_config],
                output='screen'
            )
        ]
    )

    # ======================
    # RETURN
    # ======================
    return LaunchDescription([
        declare_rviz,
        robot_state_publisher,
        stm32_driver,
        imu_node,
        ekf_node,
        rviz_node,
    ])