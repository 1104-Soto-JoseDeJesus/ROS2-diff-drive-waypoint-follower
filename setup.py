import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'diff_drive_waypoint_follower'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jose-de-jesus-soto',
    maintainer_email='joseeliaz100@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'robot_sim_node = diff_drive_waypoint_follower.robot_sim_node:main',
            'path_logger_node = diff_drive_waypoint_follower.path_logger_node:main',
            'plot_path = diff_drive_waypoint_follower.plot_path:main',
        ],
    },
)
