# Jose De Jesus Soto
# ROS 2 Differential Drive Waypoint Follower
# Robot Simulator Node

import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose2D


class RobotSimNode(Node):
    def __init__(self):
        super().__init__('robot_sim_node')

        # Robot starting pose
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        # Waypoints for the robot to drive toward
        self.waypoints = [
            (2.0, 1.0),
            (5.0, 3.0),
            (7.0, 0.0),
            (0.0, 0.0)
        ]

        self.current_waypoint_index = 0

        # Controller gains
        self.linear_gain = 0.6
        self.angular_gain = 2.0

        # Maximum velocities
        self.max_linear_velocity = 0.5
        self.max_angular_velocity = 1.5

        # Distance from waypoint where we count it as reached
        self.goal_tolerance = 0.15

        # Simulation settings
        self.dt = 0.05

        # Counter so we do not print too often
        self.counter = 0

        # Publisher for robot pose
        self.pose_publisher = self.create_publisher(Pose2D, '/robot_pose', 10)

        # Create a timer that runs update_robot() every dt seconds
        self.timer = self.create_timer(self.dt, self.update_robot)

        self.get_logger().info('Robot simulator node has started')
        self.get_logger().info('Starting waypoint follower')
        self.get_logger().info('Publishing robot pose on /robot_pose')

    def normalize_angle(self, angle):
        # Keep angle between -pi and pi
        while angle > math.pi:
            angle = angle - 2.0 * math.pi

        while angle < -math.pi:
            angle = angle + 2.0 * math.pi

        return angle

    def publish_pose(self):
        # Create Pose2D message
        pose_msg = Pose2D()

        pose_msg.x = self.x
        pose_msg.y = self.y
        pose_msg.theta = self.theta

        # Publish pose message
        self.pose_publisher.publish(pose_msg)

    def update_robot(self):
        # Stop if all waypoints have been reached
        if self.current_waypoint_index >= len(self.waypoints):
            self.get_logger().info('All waypoints reached')
            self.publish_pose()
            self.timer.cancel()
            return

        # Get current waypoint
        goal_x, goal_y = self.waypoints[self.current_waypoint_index]

        # Find distance from robot to goal
        dx = goal_x - self.x
        dy = goal_y - self.y
        distance_to_goal = math.sqrt(dx**2 + dy**2)

        # Find desired angle from robot to goal
        desired_theta = math.atan2(dy, dx)

        # Find heading error
        angle_error = desired_theta - self.theta
        angle_error = self.normalize_angle(angle_error)

        # Check if waypoint has been reached
        if distance_to_goal < self.goal_tolerance:
            self.get_logger().info(
                f'Waypoint {self.current_waypoint_index + 1} reached: ({goal_x}, {goal_y})'
            )

            self.current_waypoint_index = self.current_waypoint_index + 1
            self.publish_pose()
            return

        # Proportional controller
        linear_velocity = self.linear_gain * distance_to_goal
        angular_velocity = self.angular_gain * angle_error

        # Limit maximum linear velocity
        if linear_velocity > self.max_linear_velocity:
            linear_velocity = self.max_linear_velocity

        # Limit maximum angular velocity
        if angular_velocity > self.max_angular_velocity:
            angular_velocity = self.max_angular_velocity

        if angular_velocity < -self.max_angular_velocity:
            angular_velocity = -self.max_angular_velocity

        # Slow down forward motion if robot is facing far away from the goal
        if abs(angle_error) > 0.5:
            linear_velocity = 0.1

        # Differential drive robot motion model
        self.x = self.x + linear_velocity * math.cos(self.theta) * self.dt
        self.y = self.y + linear_velocity * math.sin(self.theta) * self.dt
        self.theta = self.theta + angular_velocity * self.dt

        # Keep theta between -pi and pi
        self.theta = self.normalize_angle(self.theta)

        # Publish current robot pose
        self.publish_pose()

        # Print robot pose once every 20 timer updates
        # Since dt = 0.05, 20 updates = 1 second
        self.counter = self.counter + 1

        if self.counter % 20 == 0:
            self.get_logger().info(
                f'Goal: ({goal_x:.1f}, {goal_y:.1f}) | '
                f'x: {self.x:.2f}, y: {self.y:.2f}, theta: {self.theta:.2f} | '
                f'distance: {distance_to_goal:.2f}'
            )


def main(args=None):
    rclpy.init(args=args)

    node = RobotSimNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()