import json, time, urllib.request
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, Float32

FOCAL_PX = 300     # rough value, calibrate later
LIMIT_CM = 8       # bigger than this is "too big"


class LlmNode(Node):
    def __init__(self):
        super().__init__('llm_node')
        self.distance = None
        self.last = 0
        self.create_subscription(Float32, '/distance', self.set_distance, 1)
        self.create_subscription(Int32, '/object/width_px', self.check, 1)

    def set_distance(self, msg):
        self.distance = msg.data

    def check(self, msg):
        if self.distance is None:
            return
        size = msg.data * self.distance / FOCAL_PX
        if size <= LIMIT_CM or time.time() - self.last < 30:
            return
        prompt = (
            f'A debris object is {size:.1f} cm wide and {self.distance:.0f} cm away. '
            f'The limit is {LIMIT_CM} cm. Write a 2-line warning asking the '
            'operator to approve or deny capture.'
        )
        body = json.dumps({
            'model': 'llama3.2:1b',
            'prompt': prompt,
            'stream': False,
            'options': {'num_ctx': 512, 'num_predict': 80},
        })
        self.get_logger().info(f'Too big ({size:.1f} cm), asking LLM...')
        reply = urllib.request.urlopen('http://localhost:11434/api/generate', body.encode())
        self.get_logger().info(json.load(reply)['response'])
        self.last = time.time()


def main():
    rclpy.init()
    rclpy.spin(LlmNode())
