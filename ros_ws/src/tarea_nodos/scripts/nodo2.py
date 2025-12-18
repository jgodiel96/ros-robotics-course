#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int32MultiArray, Int32

def calcular(data):
    A, B, C = data.data
    D = A + B - C
    rospy.loginfo("Calculado D: %s", D)
    pub.publish(D)

def escuchar():
    rospy.init_node('calcular', anonymous=True)
    rospy.Subscriber('numeros_aleatorios', Int32MultiArray, calcular)
    global pub 
    pub = rospy.Publisher('resultado_D', Int32, queue_size=10)
    rospy.spin()

if __name__ == '__main__':
    try:
        escuchar()
    except rospy.ROSInterruptException:
        pass

