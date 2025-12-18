#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int32

def mostrar_dato(data):
    rospy.loginfo("Valor de D recibido: %s", data.data)

def iniciar_nodo():
    rospy.init_node('mostrar', anonymous=True)
    rospy.Subscriber('resultado_D', Int32, mostrar_dato)
    rospy.spin()

if __name__ == '__main__':
    try:
        iniciar_nodo()
    except rospy.ROSInterruptException:
        pass

