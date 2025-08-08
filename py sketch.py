PENSANDO 		= "PENSANDO"
INICIO 		= "INICIO"
BATENDO 		= "BATENDO"
BATEU 		= "BATEU"
ESCOLHENDO_COMPRA 		= "ESCOLHENDO_COMPRA"
ESPERANDO_VOO 		= "ESPERANDO_VOO"
VOO 		= "VOO"
TODOS 		= "TODOS"

class Rodada:

    estados = ['PENSANDO', 'INICIO', 'BATENDO', 'BATEU', 'ESCOLHENDO_COMPRA', 'ESPERANDO_VOO', 'VOO', 'TODOS']

    def __init__(self, n_jogadores, i_primeiro_jogador=0):

        self.machine = StateMachine(Rodada.estados, INICIO)

		self.machine.add_transition(self.iniciar, INICIO, ESCOLHENDO_COMPRA)

		self.machine.add_transition(self.comprar_do_baralho, ESCOLHENDO_COMPRA, PENSANDO)

		self.machine.add_transition(self.comprar_do_lixo, ESCOLHENDO_COMPRA, PENSANDO)

		self.machine.add_transition(self.bater_comprando_do_lixo, ESCOLHENDO_COMPRA, BATENDO)

		self.machine.add_transition(self.passar_voo, ESPERANDO_VOO, PENSANDO)

		self.machine.add_transition(self.comprar_no_voo, ESPERANDO_VOO, VOO)

		self.machine.add_transition(self.bater_comprando_do_lixo, ESPERANDO_VOO, BATENDO)

		self.machine.add_transition(self.baixar_jogo, VOO, VOO)

		self.machine.add_transition(self.adicionar_ao_jogo, VOO, VOO)

		self.machine.add_transition(self.cancelar_voo, VOO, ESPERANDO_VOO)

		self.machine.add_transition(self.bater, VOO, BATENDO)

		self.machine.add_transition(self.checar_vitoria, VOO, BATEU)

		self.machine.add_transition(self.baixar_jogo, PENSANDO, PENSANDO)

		self.machine.add_transition(self.adicionar_ao_jogo, PENSANDO, PENSANDO)

		self.machine.add_transition(self.pegar_joker, PENSANDO, PENSANDO)

		self.machine.add_transition(self.descartar, PENSANDO, ESCOLHENDO_COMPRA)

		self.machine.add_transition(self.bater, PENSANDO, BATENDO)

		self.machine.add_transition(self.checar_vitoria, PENSANDO, BATEU)

		self.machine.add_transition(self.baixar_jogo_batendo, BATENDO, BATENDO)

		self.machine.add_transition(self.adicionar_ao_jogo_batendo, BATENDO, BATENDO)

		self.machine.add_transition(self.pegar_joker, BATENDO, BATENDO)

		self.machine.add_transition(self.descartar_batendo, BATENDO, BATEU)

		self.machine.add_transition(self.retornar_ao_estado_anterior, BATENDO, TODOS)

		self.machine.add_transition(self.checar_vitoria, BATENDO, BATEU)

        
    
	def iniciar(self):
		pass

	def comprar_do_baralho(self):
		pass

	def comprar_do_lixo(self):
		pass

	def bater_comprando_do_lixo(self):
		pass

	def passar_voo(self):
		pass

	def comprar_no_voo(self):
		pass

	def bater_comprando_do_lixo(self):
		pass

	def baixar_jogo(self, cartas):
		pass

	def adicionar_ao_jogo(self, jogo, cartas):
		pass

	def cancelar_voo(self, jogo, cartas):
		pass

	def bater(self, jogo, cartas):
		pass

	def checar_vitoria(self, jogo, cartas):
		pass

	def baixar_jogo(self, cartas):
		pass

	def adicionar_ao_jogo(self, jogo, cartas):
		pass

	def pegar_joker(self, jogo):
		pass

	def descartar(self, carta):
		pass

	def bater(self, carta):
		pass

	def checar_vitoria(self, carta):
		pass

	def baixar_jogo_batendo(self, cartas):
		pass

	def adicionar_ao_jogo_batendo(self, jogo, cartas):
		pass

	def pegar_joker(self, jogo):
		pass

	def descartar_batendo(self, carta):
		pass

	def retornar_ao_estado_anterior(self, carta):
		pass

	def checar_vitoria(self, carta):
		pass


