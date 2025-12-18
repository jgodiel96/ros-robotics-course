#!/usr/bin/env python3

import sys
import rospy
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Image
import cv2
import numpy as np
from cv_bridge import CvBridge, CvBridgeError

# Initialize the publisher and CvBridge only once
pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
puente = CvBridge()

# Initialize global variables
ultimo_tiempo_visto = None
duracion_sin_esfera = None
girando = False
tiempo_inicio_giro = None
move_cmd = Twist()  # Initialize Twist message

def image_callback(ros_image):
    global pub, move_cmd, ultimo_tiempo_visto, girando, tiempo_inicio_giro, move_cmd

    rospy.loginfo("Se entro al callback")

    # Convert ROS image to OpenCV image
    imagen_cv = puente.imgmsg_to_cv2(ros_image, "mono8")

    # Gaussian blur for noise reduction
    imagen_gris_desenfocada = cv2.medianBlur(imagen_cv, 5)

    # Search for circles in the image
    circulos = cv2.HoughCircles(imagen_gris_desenfocada, cv2.HOUGH_GRADIENT, dp=1, minDist=imagen_cv.shape[0] / 8, param1=50, param2=30, minRadius=0, maxRadius=0)

    if circulos is not None:
        # Sphere detected
        rospy.loginfo("Se encontró un círculo")
        ultimo_tiempo_visto = rospy.Time.now()
        if girando:
            girando = False  # Stop turning if it was turning
        move_linear_robot()
    else:
        rospy.loginfo("no se encontró un círculo")
        # No sphere detected
        tiempo_actual = rospy.Time.now()
        if not girando and tiempo_actual - ultimo_tiempo_visto > duracion_sin_esfera:
            # Start turning if more than 10 seconds have passed
            girando = True
            tiempo_inicio_giro = tiempo_actual
            move_360()

        if girando:
            # If it has been turning for a time equivalent to 360 degrees, turn 90 degrees and move forward
            if tiempo_actual - tiempo_inicio_giro > rospy.Duration(3.6):  # Estimation of time to turn 360 degrees
                move_90()
                rospy.sleep(0.9)  # Estimation of time to turn 90 degrees
                move_linear_robot()
                rospy.sleep(1)  # Move forward for one second
                ultimo_tiempo_visto = rospy.Time.now()  # Reset the timer

    # Publish the movement command
    pub.publish(move_cmd)

def move_linear_robot():
    move_cmd.linear.x = 0.05
    move_cmd.linear.y = 0
    move_cmd.linear.z = 0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 0

def stop_robot():
    move_cmd.linear.x = 0
    move_cmd.linear.y = 0
    move_cmd.linear.z = 0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 0

def move_90():
    move_cmd.linear.x = 0
    move_cmd.linear.y = 0
    move_cmd.linear.z = 0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 1.0

def move_360():
    move_cmd.linear.x = 0
    move_cmd.linear.y = 0
    move_cmd.linear.z = 0
    move_cmd.angular.x = 0
    move_cmd.angular.y = 0
    move_cmd.angular.z = 3.0

def main(args):
    global ultimo_tiempo_visto, move_cmd, duracion_sin_esfera, pub
    rospy.init_node('image_processing', anonymous=True)

    # Now that the node is initialized, you can set the time
    ultimo_tiempo_visto = rospy.Time.now()
    move_cmd = Twist()
    duracion_sin_esfera = rospy.Duration(10)  # 10 seconds

    # Set up the publisher and subscriber
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
    image_sub = rospy.Subscriber("/camera/rgb/image_raw", Image, image_callback)

    rospy.spin()

if __name__ == '__main__':
    main(sys.argv)