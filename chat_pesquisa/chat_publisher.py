#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class ChatPublisher(Node):
	def __init__(self, nome_usuario):
		super().__init__(f'chat_{nome_usuario}')
		self.publisher_=self.create_publisher(
			String,
			'/chat_pesquisa',
			10
		)
		self.nome_usuario=nome_usuario

	def enviar(self, texto):
		msg=String()
		msg.data=f'{self.nome_usuario}: {texto}'
		self.publisher_.publish(msg)

def main(args=None):
	rclpy.init(args=args)
	print('Seja bem vindo ao chat pesquisa!\n')
	nome = input("Qual o seu nome? ")
	node = ChatPublisher(nome)
	print("\n \n Digite suas mensagens(Ctrl+c para sair)")
	try:
		while True:
			texto=input('')
			if texto.strip():
				node.enviar(texto)
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		rclpy.shutdown()


