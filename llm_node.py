import json, time, urllib.request
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, Float32

LIMIT_PX = 2000    # too big if the ball covers more than this at about 30 cm

class LlmNode(Node):
    def __init__(self):
        super().__init__('llm_node')
        self.distance = None
        self.last = 0
        self.create_subscription(Float32, '/distance', self.set_distance, 1)
        self.create_subscription(Int32, '/object/area_px', self.check, 1)

    def set_distance(self, msg):
        self.distance = msg.data

    def check(self, msg):
        if self.distance is None or not 25 <= self.distance <= 35:
            return                      # only around 30 cm
        self.get_logger().info(f'area: {msg.data} px', throttle_duration_sec=1)
        if msg.data <= LIMIT_PX or time.time() - self.last < 30:
            return
        prompt = (f'A red ball (test debris) is {self.distance:.0f} cm away and is over '
                  'the size limit. Write a 2-line warning asking the operator to '
                  'approve or deny capture.')
        body = json.dumps({'model': 'llama3.2:1b', 'prompt': prompt, 'stream': False,
                           'options': {'num_ctx': 512, 'num_predict': 80}})
        try:
            reply = urllib.request.urlopen('http://localhost:11434/api/generate',
                                           body.encode(), timeout=120)
            self.get_logger().info(json.load(reply)['response'])
        except Exception as e:
            self.get_logger().error(f'LLM failed: {e}')
        self.last = time.time()

def main():
    rclpy.init()
    rclpy.spin(LlmNode())
