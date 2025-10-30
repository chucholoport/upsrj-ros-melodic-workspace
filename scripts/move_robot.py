#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Node: move_robot
Author: Jesus Lopez
Description:
  ROS Melodic node for JetBot wheel control using geometry_msgs/Twist.
  Compatible with Python 2.7
"""

import rospy
from geometry_msgs.msg import Twist
import sys

class MoveRobot(object):
    """
    This class provides velocity command publishing for the JetBot wheels.
    """
    def __init__(self):
        # Create publisher for /cmd_vel
        self.cmd_vel_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
        rospy.init_node('move_robot', anonymous=False)
        rospy.loginfo("MoveRobot node initialized")

    def move(self, linear_speed, angular_speed, duration):
        """
        Publish velocity commands for a specified duration.
        :param linear_speed: Forward speed in m/s
        :param angular_speed: Rotational speed in rad/s
        :param duration: Time to move in seconds
        """
        twist = Twist()
        twist.linear.x = linear_speed
        twist.angular.z = angular_speed

        rate = rospy.Rate(10)  # 10 Hz
        end_time = rospy.Time.now() + rospy.Duration(duration)
        while rospy.Time.now() < end_time and not rospy.is_shutdown():
            self.cmd_vel_pub.publish(twist)
            rate.sleep()

        # Stop robot
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        self.cmd_vel_pub.publish(twist)
        rospy.loginfo("Movement complete")

if __name__ == '__main__':
    try:
        robot = MoveRobot()

        # Example: move forward 0.2 m/s for 3 seconds
        linear = 0.2
        angular = 0.0
        duration = 3.0

        # Allow custom args from terminal
        if len(sys.argv) == 4:
            linear = float(sys.argv[1])
            angular = float(sys.argv[2])
            duration = float(sys.argv[3])

        robot.move(linear, angular, duration)

    except rospy.ROSInterruptException:
        pass
