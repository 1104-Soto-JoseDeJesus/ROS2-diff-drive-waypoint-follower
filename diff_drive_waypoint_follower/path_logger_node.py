# Jose De Jesus Soto
# ROS 2 Differential Drive Waypoint Follower
# Path Logger Node

import csv
import os

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose2D


class PathLoggerNode(Node):
    def __init__(self):
        super().__init__('path_logger_node')

        # Lists to store robot path points
        self.x_positions = []
        self.y_positions = []

        # Counter so we do not print too often
        self.counter = 0

        # Folder and file path where the robot path will be saved
        self.results_folder = os.path.expanduser(
            '~/ros2_ws/src/diff_drive_waypoint_follower/results'
        )

        self.csv_file_path = os.path.join(self.results_folder, 'robot_path.csv')

        # Make sure the results folder exists
        os.makedirs(self.results_folder, exist_ok=True)

        # Subscribe to robot pose topic
        self.pose_subscriber = self.create_subscription(
            Pose2D,
            '/robot_pose',
            self.pose_callback,
            10
        )

        self.get_logger().info('Path logger node has started')
        self.get_logger().info('Subscribed to /robot_pose')
        self.get_logger().info(f'Path will be saved to: {self.csv_file_path}')

    def pose_callback(self, pose_msg):
        # Save the current robot position
        self.x_positions.append(pose_msg.x)
        self.y_positions.append(pose_msg.y)

        # Count received pose messages
        self.counter = self.counter + 1

        # Print every 20 received messages
        if self.counter % 20 == 0:
            self.get_logger().info(
                f'Received {self.counter} pose messages | '
                f'Current position: x = {pose_msg.x:.2f}, y = {pose_msg.y:.2f}'
            )

    def save_path_to_csv(self):
        # Do not save if no points were received
        if len(self.x_positions) == 0:
            self.get_logger().warn('No path points received. CSV file was not saved.')
            return

        # Open the CSV file for writing
        with open(self.csv_file_path, mode='w', newline='') as file:
            writer = csv.writer(file)

            # Write column headers
            writer.writerow(['x', 'y'])

            # Write each saved robot position
            for x, y in zip(self.x_positions, self.y_positions):
                writer.writerow([x, y])

        self.get_logger().info(
            f'Saved {len(self.x_positions)} path points to {self.csv_file_path}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = PathLoggerNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.save_path_to_csv()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()