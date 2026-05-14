# Jose De Jesus Soto
# ROS 2 Differential Drive Waypoint Follower
# Launch File

from launch import LaunchDescription
from launch.actions import TimerAction
from launch_ros.actions import Node


def generate_launch_description():
    path_logger_node = Node(
        package='diff_drive_waypoint_follower',
        executable='path_logger_node',
        name='path_logger_node',
        output='screen'
    )

    robot_sim_node = Node(
        package='diff_drive_waypoint_follower',
        executable='robot_sim_node',
        name='robot_sim_node',
        output='screen'
    )

    delayed_robot_sim_node = TimerAction(
        period=1.0,
        actions=[robot_sim_node]
    )

    return LaunchDescription([
        path_logger_node,
        delayed_robot_sim_node
    ])