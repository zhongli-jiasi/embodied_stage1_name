#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

def callback(data):
    rospy.loginfo(f"收到：{data.data}")

rospy.init_node('subscriber_node')
rospy.Subscriber('/status_topic', String, callback)
rospy.spin()