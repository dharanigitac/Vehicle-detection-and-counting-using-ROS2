Vehicle Detection and Counting using ROS2
Project Description

This repository contains a ROS2 package for real-time vehicle detection and counting. The system uses computer vision techniques to identify vehicles in a video stream or image topic, and then tracks and counts them as they pass through a predefined region. This project is ideal for traffic monitoring, intelligent transportation systems, and educational purposes.
Key Features

    Vehicle Detection: Utilizes modern computer vision models to accurately detect various types of vehicles.

    Real-time Counting: Provides a real-time count of vehicles that have passed through a specified area.

    ROS2 Integration: Seamlessly integrates with the ROS2 ecosystem, allowing for easy data exchange and modularity with other ROS2 nodes.

    Customizable: The detection zone and counting parameters can be easily configured to suit different scenarios.

Installation and Setup
Prerequisites

    ROS2 (Humble Hawksbill or newer is recommended)

    Python 3

    OpenCV

    The cv_bridge ROS2 package

Building the Package

    Navigate to your ROS2 workspace's src directory:

    cd ~/your_ros2_ws/src

    Clone this repository into the src folder:

    git clone [https://github.com/dharanigitac/Vehicle-detection-and-counting-using-ROS2.git](https://github.com/dharanigitac/Vehicle-detection-and-counting-using-ROS2.git)

    Go back to the root of your workspace and build the package:

    cd ~/your_ros2_ws/
    colcon build

Usage
Running the Node

After building the package, you can run the main node using ros2 run:

ros2 run vehicle_detector vehicle_detector_node

Note: Make sure to source your workspace before running the node:

source install/setup.bash

Contributing

If you'd like to contribute, please fork the repository and create a pull request. We welcome any improvements, bug fixes, or new features.
License

This project is licensed under the MIT License.
Credits

    Author: Dharani Gunasekaran

    This project was inspired by the need for accessible and educational tools for traffic analysis using ROS2.
