import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class CameraNode(Node):
    def __init__(self):
        super().__init__('camera_node')
        self.pub = self.create_publisher(Image, '/camera/image', 1)
        self.cam = cv2.VideoCapture('/dev/v4l/by-id/usb-Ingenic_Semiconductor_Co._Ltd_HD_Web_Camera_1234567890-video-index0', cv2.CAP_V4L2)
        # self.cam.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
        # self.cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
        self.bridge = CvBridge()
        self.create_timer(0.1, self.send_frame)   # 10 times a second

    def send_frame(self):
        ok, frame = self.cam.read()
        if ok:

            frame = cv2.resize(frame, (320, 240))
            self.pub.publish(self.bridge.cv2_to_imgmsg(frame, 'bgr8'))
        else:
            self.get_logger().warn('No frame from camera', throttle_duration_sec=2)

def main():
    rclpy.init()
    rclpy.spin(CameraNode())

if __name__ == '__main__':
    main()
