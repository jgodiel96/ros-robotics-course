# ROS Robotics Course

Repositorio de proyectos de robótica desarrollados con **Robot Operating System (ROS)**, incluyendo simulaciones de robots móviles, navegación autónoma, SLAM y procesamiento de sensores.

## Proyectos

### Curso de Capacitación en ROS - PUCP

Los siguientes proyectos fueron desarrollados como parte del **Curso de Capacitación en Robot Operating System (ROS)** impartido por la **Pontificia Universidad Católica del Perú (PUCP)**, una de las universidades más prestigiosas de Perú y Latinoamérica, reconocida por su excelencia en ingeniería y tecnología.

| Paquete | Descripción | Temas |
|---------|-------------|-------|
| `evarobot` | Robot diferencial educativo con navegación autónoma y SLAM | Navegación, Mapping, Sensores |
| `ackermann_vehicle` | Robot móvil con geometría de dirección Ackermann | Cinemática, Control, Gazebo |
| `my_robot` | Robot personalizado con sensor Velodyne HDL-32 LiDAR | Point Clouds, URDF/XACRO |
| `tarea_nodos` | Comunicación entre nodos ROS con Python | Topics, Publishers, Subscribers |
| `tf_robot` | Transformadas y procesamiento de imágenes | TF, OpenCV, Visión |

## Requisitos

- **ROS Noetic** (Ubuntu 20.04)
- **Gazebo 11**
- **RViz**

```bash
sudo apt-get install ros-noetic-gazebo-ros-pkgs ros-noetic-rviz \
    ros-noetic-robot-state-publisher ros-noetic-joint-state-publisher-gui \
    ros-noetic-xacro ros-noetic-ackermann-msgs ros-noetic-slam-gmapping
```

## Estructura

```
ros-robotics-course/
├── ros_ws/src/
│   ├── ackermann_vehicle/  # Robot tipo auto
│   ├── evarobot/           # Robot diferencial
│   ├── my_robot/           # Robot con Velodyne LiDAR
│   ├── tarea_nodos/        # Scripts Python
│   ├── tf_robot/           # Transformadas
│   └── world/              # Mundos Gazebo
└── docs/
    ├── tareas/             # Reportes de proyectos
    ├── material-curso/     # Material teórico
    └── arduino/            # Integración Arduino-ROS
```

## Instalación

```bash
git clone https://github.com/TU_USUARIO/ros-robotics-course.git
mkdir -p ~/catkin_ws/src
cp -r ros-robotics-course/ros_ws/src/* ~/catkin_ws/src/
cd ~/catkin_ws && catkin_make
source devel/setup.bash
```

## Uso

```bash
# EvaRobot
roslaunch evarobot_simulation evarobot.launch

# Ackermann Vehicle
roslaunch ackermann_vehicle_gazebo ackermann_vehicle.launch

# My Robot con Velodyne
roslaunch my_robot world.launch
```

## Autor

**Jorge Godiel**

---

> *Proyectos desarrollados en el Curso de Capacitación en ROS de la Pontificia Universidad Católica del Perú (PUCP) - 2023*
