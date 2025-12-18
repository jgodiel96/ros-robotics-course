#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int32MultiArray
import random

def generador_numeros():
    rospy.init_node('generador_numeros', anonymous=True)
    pub = rospy.Publisher('numeros_aleatorios', Int32MultiArray, queue_size=10)
    rate = rospy.Rate(1) # 1 Hz
    
    while not rospy.is_shutdown():
        nums_aleat = Int32MultiArray(data=[random.randint(1, 100) for _ in range(3)])
        rospy.loginfo("Numeros generados: %s", nums_aleat.data)
        pub.publish(nums_aleat)
        rate.sleep()

if __name__ == '__main__':
    try:
        generador_numeros()
    except rospy.ROSInterruptException:
        pass

