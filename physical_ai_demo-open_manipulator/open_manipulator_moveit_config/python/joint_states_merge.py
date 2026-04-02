#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class JointStatesMerge(Node):
    def __init__(self):
        super().__init__('joint_states_merge')
        self.pub = self.create_publisher(JointState, '/joint_states', 10)

        self.last_left = None
        self.last_right = None

        # joint_states는 보통 BEST_EFFORT로 나옴 → Sub도 BEST_EFFORT로 맞추는 게 안전
        from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=5,
        )

        self.create_subscription(JointState, '/left/joint_states', self.cb_left, qos)
        self.create_subscription(JointState, '/right/joint_states', self.cb_right, qos)

        self.timer = self.create_timer(0.02, self.tick)  # 50Hz 정도

    def cb_left(self, msg):  self.last_left = msg
    def cb_right(self, msg): self.last_right = msg

    def tick(self):
        if self.last_left is None or self.last_right is None:
            return

        out = JointState()
        # stamp는 최신값으로
        out.header.stamp = self.get_clock().now().to_msg()
        # out.header.frame_id = self.last_left.header.frame_id or self.last_right.header.frame_id
        out.header.frame_id = "base"
        out.name = list(self.last_left.name) + list(self.last_right.name)
        out.position = list(self.last_left.position) + list(self.last_right.position)

        # velocity/effort 길이가 name과 다를 수 있어 방어(없으면 비움)
        if len(self.last_left.velocity) == len(self.last_left.name) and len(self.last_right.velocity) == len(self.last_right.name):
            out.velocity = list(self.last_left.velocity) + list(self.last_right.velocity)
        if len(self.last_left.effort) == len(self.last_left.name) and len(self.last_right.effort) == len(self.last_right.name):
            out.effort = list(self.last_left.effort) + list(self.last_right.effort)

        self.pub.publish(out)

def main():
    rclpy.init()
    node = JointStatesMerge()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
