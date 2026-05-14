# Jose De Jesus Soto
# ROS 2 Differential Drive Waypoint Follower
# Plot Robot Path

import csv
import os

import matplotlib.pyplot as plt


def main():
    # Folder and file paths
    results_folder = os.path.expanduser(
        '~/ros2_ws/src/diff_drive_waypoint_follower/results'
    )

    csv_file_path = os.path.join(results_folder, 'robot_path.csv')
    plot_file_path = os.path.join(results_folder, 'robot_path_plot.png')

    # Make sure the results folder exists
    os.makedirs(results_folder, exist_ok=True)

    # Lists to store path data
    x_positions = []
    y_positions = []

    # Waypoints used by the robot simulator
    waypoints = [
        (2.0, 1.0),
        (5.0, 3.0),
        (7.0, 0.0),
        (0.0, 0.0)
    ]

    # Check that the CSV file exists
    if not os.path.exists(csv_file_path):
        print(f'Could not find CSV file: {csv_file_path}')
        print('Run the robot_sim_node and path_logger_node first.')
        return

    # Read robot path data from CSV file
    with open(csv_file_path, mode='r') as file:
        reader = csv.DictReader(file)

        for row in reader:
            x_positions.append(float(row['x']))
            y_positions.append(float(row['y']))

    # Check that path data was loaded
    if len(x_positions) == 0:
        print('CSV file was found, but it has no path data.')
        return

    # Separate waypoint x and y values for plotting
    waypoint_x = [point[0] for point in waypoints]
    waypoint_y = [point[1] for point in waypoints]

    # Create path plot
    plt.figure()

    # Plot robot path
    plt.plot(x_positions, y_positions, label='Robot Path')

    # Plot waypoints
    plt.scatter(waypoint_x, waypoint_y, label='Waypoints')

    # Label each waypoint
    for index, point in enumerate(waypoints):
        plt.text(point[0], point[1], f'  WP{index + 1}')

    # Mark start point
    plt.scatter(x_positions[0], y_positions[0], label='Start')

    # Mark end point
    plt.scatter(x_positions[-1], y_positions[-1], label='End')

    # Plot formatting
    plt.title('ROS 2 Differential Drive Waypoint Follower')
    plt.xlabel('X Position (m)')
    plt.ylabel('Y Position (m)')
    plt.axis('equal')
    plt.grid(True)
    plt.legend()

    # Save and show plot
    plt.savefig(plot_file_path, dpi=300)
    print(f'Saved path plot to: {plot_file_path}')

    plt.show()


if __name__ == '__main__':
    main()