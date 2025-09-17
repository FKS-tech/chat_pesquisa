#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime
import os


class ChatLogger(Node):
	def __init__(self):
		super().__init__('chat_logger')
		self.subscription=self.create_subscription(
			String, 
			'/chat_pesquisa',
			self.callback, 
			10
		)
		self.historico=os.path.expanduser('~/ros2_ws/chat_historico.txt')
		self.get_logger().info(f'Salvo em: {self.historico}')

	def callback(self, msg):
		timesaved=datetime.now().strftime('%d/%m/%Y %H:%M:%S')
		estrutura=f'[{timesaved}] {msg.data}\n'
		with open(self.historico, 'a') as f:
			f.write(estrutura)
		self.get_logger().info(f'Mensagem salva')

def main(args=None):
	rclpy.init(args=args)
	node=ChatLogger()
	try:
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		rclpy.shutdown()


if __name__ == '__main__':
	main()
