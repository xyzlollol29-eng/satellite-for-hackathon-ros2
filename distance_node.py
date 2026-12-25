import glob
import serial
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class DistanceNode(Node):
    def __init__(self):
        super().__init__('distance_node')
        port = glob.glob('/dev/serial/by-id/*')[0]
        self.esp = serial.Serial(port, 115200, timeout=0.1)
        self.pub = self.create_publisher(Float32, '/distance', 1)
        self.create_timer(0.1, self.read)

    def read(self):
        line = self.esp.readline().decode(errors='ignore').strip()
        try:
            self.pub.publish(Float32(data=float(line)))
        except ValueError:
            pass

def main():
    rclpy.init()
    rclpy.spin(DistanceNode())
