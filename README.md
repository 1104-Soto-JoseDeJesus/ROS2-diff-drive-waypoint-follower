#Jose De Jesus Soto
# ROS 2 Differential Drive Waypoint Follower

This project is a ROS 2 Python simulation of a differential drive robot following 2D waypoints.

The robot starts at the origin, drives toward each waypoint using a proportional controller, publishes its live pose on a ROS 2 topic, logs the robot path to a CSV file, and generates a plot of the completed trajectory.

## Project Overview

The goal of this project is to demonstrate a basic robotics workflow using ROS 2.

The system is made of two ROS 2 nodes:

1. `robot_sim_node`
   - Simulates differential-drive robot motion
   - Follows a list of waypoints
   - Publishes the robot pose on `/robot_pose`

2. `path_logger_node`
   - Subscribes to `/robot_pose`
   - Stores the robot position over time
   - Saves the path to a CSV file

A separate plotting script reads the saved path and generates a PNG image of the robot trajectory.

## Robot Motion Model

The robot pose is represented as:

x = robot x-position
y = robot y-position
theta = robot heading angle

The robot motion is updated using:


x_new = x + v * cos(theta) * dt
y_new = y + v * sin(theta) * dt
theta_new = theta + w * dt

where:


v = linear velocity
w = angular velocity
dt = simulation time step


## Waypoint Controller

For each waypoint, the robot computes:

dx = goal_x - x
dy = goal_y - y
distance_to_goal = sqrt(dx^2 + dy^2)
desired_theta = atan2(dy, dx)
angle_error = desired_theta - theta

The velocity commands are generated using proportional control:

linear_velocity = linear_gain * distance_to_goal
angular_velocity = angular_gain * angle_error

The robot switches to the next waypoint once it is within the goal tolerance.

## Project Structure

```text
diff_drive_waypoint_follower/
├── diff_drive_waypoint_follower/
│   ├── robot_sim_node.py
│   ├── path_logger_node.py
│   └── plot_path.py
├── launch/
│   └── waypoint_follower_launch.py
├── results/
│   ├── robot_path.csv
│   └── robot_path_plot.png
├── package.xml
├── setup.py
└── README.md
```

## How to Run

First, source ROS 2 and the workspace:

source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash

Build the package:

cd ~/ros2_ws
colcon build --packages-select diff_drive_waypoint_follower
source install/setup.bash

Launch the robot simulation and path logger:

ros2 launch diff_drive_waypoint_follower waypoint_follower_launch.py

Then generate the plot:

ros2 run diff_drive_waypoint_follower plot_path

The output files are saved in:

results/robot_path.csv
results/robot_path_plot.png


## Output

The robot follows the waypoint path and returns to the origin.

![Robot Path](results/robot_path_plot.png)


## Future Improvements

Future improvements include:

- Add live visualization in RViz
- Add adjustable waypoints from a separate topic
- Add obstacle avoidance
- Add a Gazebo simulation version
- Add a URDF robot model
- Add launch parameters for controller gains and waypoint selection