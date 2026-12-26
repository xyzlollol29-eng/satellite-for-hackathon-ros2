import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Int32
from cv_bridge import CvBridge

class DetectorNode(Node):
    def __init__(self):
        super().__init__('detector_node')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image', self.detect, 1)
        self.area_pub = self.create_publisher(Int32, '/object/area_px', 1)
        self.view_pub = self.create_publisher(Image, '/detector/image', 1)

    def detect(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        # red sits at both ends of the colour scale
        mask = (cv2.inRange(hsv, (0, 90, 50), (10, 255, 255)) |
                cv2.inRange(hsv, (160, 90, 50), (180, 255, 255)))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if contours:
            c = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(c)
            if area > 100:
                (x, y), r = cv2.minEnclosingCircle(c)
                cv2.circle(frame, (int(x), int(y)), int(r), (0, 255, 0), 3)
                self.area_pub.publish(Int32(data=int(area)))

        self.view_pub.publish(self.bridge.cv2_to_imgmsg(frame, 'bgr8'))

def main():
    rclpy.init()
    rclpy.spin(DetectorNode())
