# satellite-for-hackathon-ros2# DebrisClean-1

## Install
```bash
sudo apt install ros-jazzy-cv-bridge ros-jazzy-rqt-image-view python3-opencv v4l-utils
```

## Build
Put the `debrisclean` folder in `~/debris_ws/src`, then:
```bash
source /opt/ros/jazzy/setup.bash
cd ~/debris_ws
colcon build --symlink-install
source install/setup.bash
```

## Run (separate terminals)
```bash
>source /opt/ros/jazzy/setup.bash
>source ~/debris_ws/install/setup.bash
add these ^^^^^ if package error
ros2 run debrisclean camera
ros2 run debrisclean detector
ros2 run rqt_image_view rqt_image_view
```

## Stop all nodes
```bash
pkill -f debrisclean
```
