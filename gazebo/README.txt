Gazebo test kit (cars + people + tanks in one .sdf, tanks built in)
1. python3 make_world.py            -> mixed.sdf  (options: --alt --sun --yaw --occlude --only)
2. T1: ign gazebo mixed.sdf --render-engine ogre   (press play)
   T2: ros2 run ros_gz_bridge parameter_bridge /overhead_cam@sensor_msgs/msg/Image[ignition.msgs.Image
   T3: SCENARIO=TC06_baseline CONF=0.25 python3 yolo_node.py     (best.pt in same folder)
   T4: ros2 run rqt_image_view rqt_image_view    (pick /yolo/debug_image)
3. python3 summarize.py
