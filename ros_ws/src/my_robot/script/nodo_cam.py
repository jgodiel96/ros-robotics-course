#!/usr/bin/env python3

import rospy

from std_msgs.msg import String
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Image

import cv2
import numpy as np
from cv_bridge import CvBridge, CvBridgeError

def image_callback(ros_image):
    pub=rospy.Publisher('/cmd_vel',Twist,queue_size=1)

#imagen de lo que esta viendo el robot en el instante, aqui se ejecuta CVbridge
    bridge=CvBridge()
    
    cv_image = bridge.imgmsg_to_cv2(ros_image,"passthrough") #revisar "passthrough", no usar bgr8
    
    #procesar la imagen guardada la variable cv_image para identificar
    #pixeles blancos 
    
    #definir los limites de los rangos de color
    
    hsv_image = cv2.cvtColor(rgb_image, cv2.COLOR_BGR2HSV)
    move_cmd=Twist()
    
    # En base a la logica de proc de imagenes
    # Estado1 => esfera que esta al frente del robot
    # Estado2 => No hay esfera en el campo de vision del robot
    
    # Si Estado1=true
    # Publico por cmd_vel comandos para que el robot avance
    
    #Si estado2=true
    # publico por cmd_vel comandos para que el robot gire en su propio eje 360
    # publica comandos para que gire 90º
    # publicar comandos para que el robot avance

    pub.publish(move_cmd)
    
def move_linear_robot():
    move_cmd.linear.x =  0.1
    move_cmd.linear.y =  0
    move_cmd.linear.z =  0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 0
    
def stop_robot():
    move_cmd.linear.x =  0
    move_cmd.linear.y =  0
    move_cmd.linear.z =  0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 0

def move_90():
    move_cmd.linear.x =  0
    move_cmd.linear.y =  0
    move_cmd.linear.z =  0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 0.1
    
def move_360():
    move_cmd.linear.x =  0
    move_cmd.linear.y =  0
    move_cmd.linear.z =  0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 0.1
    
def main(args):
    rospy.init_node('image_processing',anonymous=True)
    image_sub=rospy.Subscriber("/camera/iamge_raw",Image,image_callback)

if __name__= '__main__':
    main(sys.argv)
    
