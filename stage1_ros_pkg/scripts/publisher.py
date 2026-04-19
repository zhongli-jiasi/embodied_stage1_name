#!/usr/bin/env python3
import rospy
from std_msgs.msg import String
import time

rospy.init_node('publisher_node')
pub = rospy.Publisher('/status_topic', String, queue_size=10)
rate = rospy.Rate(1)  # 1Hz

count = 0
while not rospy.is_shutdown():
    msg = f"计数：{count} | 时间：{time.ctime()}"
    pub.publish(msg)
    rospy.loginfo(f"发布：{msg}")
    count += 1
    rate.sleep()