#! /usr/bin/env python3
 
"""
Description:
    This ROS 2 node subscribes to "Hello World" messages on a topic.
    It demonstrates basic ROS concepts such as node creation and subscribing.
-------
Publishing Topics:
    None
-------
Subscription Topics:
    The channel containing the "Hello World" messages
    /py_example_topic - std_msgs/String
-------
Author: Tiwtas Pattham
Date: November 2026 
"""

import rclpy # Import the ROS 2 client library for Python
from rclpy.node import Node # Import the Node class for creating ROS 2 nodes
from std_msgs.msg import String # Import the String message type for subscribing

class MinimalPySubcriber(Node):

    def __init__(self):
        super().__init__('minimal_py_subscriber')

        self.subscriber_1 =  self.create_subscription(String,'/py_example_topic',self.listener_callback,10)

    def listener_callback(self,msg):

        self.get_logger().info(f'I heard : "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)

    minimal_py_subscriber = MinimalPySubcriber()

    rclpy.spin(minimal_py_subscriber)

    minimal_py_subscriber.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()

