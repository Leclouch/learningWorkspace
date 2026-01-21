#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class TurtleCmdVelPublisher(Node):
    def __init__(self):
        super().__init__('turtle_cmd_vel_publisher')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        timer_period = 1.0 
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.get_logger().info('TurtleCmdVelPublisher started, publishing to /turtle1/cmd_vel')

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 2.0
        msg.angular.z = 1.0
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published linear.x={msg.linear.x} angular.z={msg.angular.z}')


def main(args=None):
    rclpy.init(args=args) 
    rclpy.spin(TurtleCmdVelPublisher())


if __name__ == '__main__':
    main()
