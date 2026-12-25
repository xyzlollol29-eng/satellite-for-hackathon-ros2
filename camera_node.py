import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class CameraNode(Node):
    def __init__(self):
        super().__init__('camera_node')
        self.pub = self.create_publisher(Image, '/camera/image', 10)
        self.cam = cv2.VideoCapture(0)
        self.bridge = CvBridge()
        self.create_timer(0.1, self.send_frame)   # 10 times a second

    def send_frame(self):
        ok, frame = self.cam.read()
        if ok:
            self.pub.publish(self.bridge.cv2_to_imgmsg(frame, 'bgr8'))

def main():
    rclpy.init()
    rclpy.spin(CameraNode())

if __name__ == '__main__':
    main()
