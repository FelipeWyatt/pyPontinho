# Pontinho - Jogo de Cartas
# Filename: pontinho.py
# Author: Felipe Wyatt
# Date: 14/07/2025
# Description: Programa que implementa a máquina de estados e funcionamento do jogo de cartas Pontinho.
# Copyright: Copyright (c) 2025 Felipe Wyatt
# Version: 2.0.0
# Contact: felipe.wvarga@gmail.com

from FSM import StateMachine
from itertools import combinations
import random

# Estados
INICIO              = 'Inicio'
PENSANDO            = 'Pensando'
ESCOLHENDO_COMPRA   = 'Escolhendo compra'
VOO                 = 'Voo'
ESPERANDO_VOO       = 'Esperando Voo'
BATENDO             = 'Batendo'
BATEU               = 'Bateu'


VALORES = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
NAIPES = ['Paus', 'Copas', 'Espadas', 'Ouros']
DICT_VALORES = {'joker':-1, 'A':0, '2':1, '3':2, '4':3, '5':4, '6':5, '7':6, '8':7, '9':8, '10':9, 'J':10, 'Q':11, 'K':12}

PONTUACAO_CARTAS = {'2':2, '3':3, '4':4, '5':5, '6':6, '7':7, '8':8, '9':9, '10':10, 'J':10, 'Q':10, 'K':10, 'A':15, 'joker':20}

# Spades: U+2660 (♠)
# Hearts: U+2665 (♥)
# Diamonds: U+2666 (♦)
# Clubs: U+2663 (♣) 
SIMBOLOS = {'Paus':'♣', 'Copas':'♥', 'Espadas':'♠', 'Ouros':'♦'}

# Gerando as cartas
NOVO_BARALHO = [(valor, naipe) for naipe in NAIPES for valor in VALORES]
NOVO_BARALHO = [(valor, naipe) for valor in VALORES for naipe in NAIPES ]
iVALOR = 0
iNAIPE = 1

# Useful methods
def checar_sequencia(cartas = []) -> tuple: # -> (sequência válida, [jogo ordenado])

    def checar_sequencia_ordenada(seq, n_jokers):
        for i in range(len(seq) - 1): 
            # itera até a penúltima carta
            dist = seq[i+1] - seq[i]
            if dist == 0:
                return False
            n_jokers = n_jokers - dist + 1
        return n_jokers >= 0
    
    if len(cartas) < 3:
        return (False, None)
    
    jokers_cartas = [carta for carta in cartas if carta[iVALOR] == 'joker']
    n_jokers = len(jokers_cartas)
    cartas = [carta for carta in cartas if carta[iVALOR] != 'joker']
    naipes_cartas = [carta[iNAIPE] for carta in cartas]
    valores_cartas = [carta[iVALOR] for carta in cartas]
    numeros_cartas = [DICT_VALORES[valor] for valor in valores_cartas]
    sequencia = sorted(numeros_cartas)

    # Mais de um naipe
    if len(set(naipes_cartas)) > 1:
        return (False, None)

    # se tiver 2 áses
    if sequencia.count(0) == 2:
        sequencia.remove(0)
        sequencia.append(13)

    # checa se tem cartas repetidas
    if len(sequencia) != len(set(sequencia)):
        return (False, None)
    

    # se tiver 1 ás, testa com ele no início e na ponta
    if sequencia.count(0) == 1 and sequencia.count(13) == 0:
        if not checar_sequencia_ordenada(sequencia, n_jokers):
            # ás no início não funcionou
            sequencia.remove(0)
            sequencia.append(13)
            if not checar_sequencia_ordenada(sequencia, n_jokers):
                return (False, None)
    else:
        # se não tiver nenhum, testa sequencia normalmente
        if not checar_sequencia_ordenada(sequencia, n_jokers):
            return (False, None)
        
    # Se chegou até aqui então sequência é válida
    jogo_ordenado = []
    for i in range(len(sequencia) - 1):
        for j, carta in enumerate(cartas):
            if sequencia[i] == DICT_VALORES[carta[iVALOR]]:
                jogo_ordenado.append(cartas.pop(j))
                break
        dist = sequencia[i+1] - sequencia[i]
        while dist > 1:
            jogo_ordenado.append(jokers_cartas.pop())
            dist -= 1
            n_jokers -= 1

    # Adiciona última carta e jokers
    jogo_ordenado.append(cartas.pop()) 
    while n_jokers > 0:
        jogo_ordenado.append(jokers_cartas.pop())
        n_jokers -= 1

    return (True, jogo_ordenado)

def checar_trinca(cartas = []) -> tuple:

    if len(cartas) < 3:
        return (False, None)
    
    jokers_cartas = [carta for carta in cartas if carta[iVALOR] == 'joker']
    n_jokers = len(jokers_cartas)
    cartas = [carta for carta in cartas if carta[iVALOR] != 'joker']
    valores_cartas = [carta[iVALOR] for carta in cartas]
    naipes_cartas = [carta[iNAIPE] for carta in cartas]
    n_naipes = len(set(naipes_cartas))
    
    # se tem joker
    if n_jokers > 0:
        return (False, None)
    
    # Mais de um valor
    if len(set(valores_cartas)) > 1:
        return (False, None)
    
    # Menos de dois naipes
    if n_naipes < 3:
        return (False, None)
    
    # checa se pelo menos um naipe está duplicado
    if n_naipes == 4:
        if len(cartas) < 5:
            return (False, None)


    jogo_ordenado = []
    # adiciona na ordem de preferência dos naipes    
    for naipe in NAIPES:
        while [carta[iNAIPE] for carta in cartas].count(naipe) > 0:
            for i, carta in enumerate(cartas):
                if carta[iNAIPE] == naipe: 
                    jogo_ordenado.append(cartas.pop(i))
                    break

    return (True, jogo_ordenado)

def checar_jogo(cartas = []) -> tuple:
    resultado, jogo_ordenado = checar_sequencia(cartas)
    if resultado:
        return (resultado, jogo_ordenado, 'seq')
    
    resultado, jogo_ordenado = checar_trinca(cartas)
    if resultado:
        return (resultado, jogo_ordenado, 'tri')
    
    return (False, None, None)

def pontos_carta(carta : tuple) -> int:
    return PONTUACAO_CARTAS[carta[iVALOR]]

def soma_pontos_cartas(cartas : list) -> int:
    return sum([pontos_carta(carta) for carta in cartas])

def carta_to_str(carta) -> str:
    if carta[iVALOR] == 'joker':
        return 'JOKER'
    else:
        return carta[iVALOR] + SIMBOLOS[carta[iNAIPE]] 

def bot_avalia_jogos(cartas : list):
    jogos_possiveis = []
    for n in range(3, len(cartas)+1):
        for combinacao in combinations(cartas, n):
            resultado, jogo_ordenado, tipo = checar_jogo(list(combinacao))
            if resultado:
                jogos_possiveis.append((soma_pontos_cartas(jogo_ordenado), jogo_ordenado, tipo))
    
    if len(jogos_possiveis) > 0:
        maior_pontos = 0
        melhor_jogo = None
        for pontos, jogo_ordenado, tipo in jogos_possiveis:
            if pontos > maior_pontos or (pontos == maior_pontos and tipo == 'seq'): # prioriza sequencias
                maior_pontos = pontos
                melhor_jogo = jogo_ordenado
        
        return melhor_jogo
    return None

def bot_avalia_adicionar_aos_jogos(jogos : list, cartas : list):
    jogos_possiveis = []
    # jogos deve ser uma lista de objetos da classe Jogo
    for jogo in jogos:
        cartas_do_jogo = jogo.cartas
        for n in range(1, len(cartas)+1):
            for combinacao in combinations(cartas, n):
                resultado, jogo_ordenado, tipo = checar_jogo(cartas_do_jogo + list(combinacao))
                if resultado:
                    # (pontuação gerada, cartas a adicionar, jogo alvo)
                    jogos_possiveis.append((soma_pontos_cartas(list(combinacao)), list(combinacao), jogo))
    
    if len(jogos_possiveis) > 0:
        maior_pontos = 0
        melhores_cartas = None
        melhor_jogo = None
        for pontos, cartas_a_adicionar, jogo_alvo in jogos_possiveis:
            if pontos > maior_pontos:
                maior_pontos = pontos
                melhores_cartas = cartas_a_adicionar
                melhor_jogo = jogo_alvo
        
        return (melhor_jogo, melhores_cartas)
    return None, None



# Classes
class Jogador:

    def __init__(self, nome):
        self.nome = nome
        self.mao = []
    
    def comprar(self, carta):
        self.mao.append(carta)
    
    @property
    def n_cartas_mao(self):
        return len(self.mao)
    
    def __str__(self):
        msg = self.nome + "\nMão: "
        for carta in self.mao:
            msg += carta_to_str(carta) + ' ' 

        return msg + '\n'

class Jogo:

    idx_cont = 0

    def __init__(self, cartas=[]):
        # verificação do jogo deve ser feita antes de criar um objeto desta classe
        _, self.cartas, self.tipo = checar_jogo(cartas)
        self.idx = Jogo.idx_cont
        Jogo.idx_cont += 1

    def adicionar_cartas(self, cartas):
        if type(cartas) == tuple:
            cartas = [cartas]

        elif not type(cartas) == list:        
            raise TypeError('Param cartas deve ser tuple ou list of tuples.')
        
        resultado, jogo, _ = checar_jogo(self.cartas + cartas)
        if resultado:
            self.cartas = jogo
        
        return resultado
    
    def __str__(self):
        msg = f"Jogo {self.idx}: "
        for carta in self.cartas:
            msg += carta_to_str(carta) + ' ' 
        return msg + '\n'



class Mesa:

    def __init__(self):
        # lista de jogos
        self.jogos = []

        self.baralho = NOVO_BARALHO + NOVO_BARALHO + [('joker', 'joker'), ('joker', 'joker'), ('joker', 'joker')]
        random.shuffle(self.baralho)

        self.lixo = []
        self.lixo_compravel = False

    def adicionar_jogo(self, cartas) -> bool:
        resultado, _, _ = checar_jogo(cartas)
        if resultado:
            self.jogos.append(Jogo(cartas))
        return resultado

    def adicionar_ao_jogo(self, jogo, cartas) -> bool:
        if jogo not in self.jogos:
            raise ValueError(f"Objeto {jogo} não existe na Mesa.")
    
        for jogo_ in self.jogos:
            if jogo_ == jogo:
                return jogo_.adicionar_cartas(cartas)
        return False
    
    def comprar_do_baralho(self):
        return self.baralho.pop()
    
    def comprar_do_lixo(self):
        self.lixo_compravel = False
        return self.lixo.pop()
    
    def adicionar_ao_lixo(self, carta):
        self.lixo_compravel = True
        self.lixo.append(carta)
    
    def __str__(self):

        msg = "".join([str(jogo) for jogo in self.jogos])
        linhas = msg.split('\n')
        tamanho = max([len(l) for l in linhas])
        msg = f"+{'-'*(tamanho//2)} MESA {'-'*(tamanho//2)}+\n" + msg + '+' + '-'*(tamanho + 5) + '+\n'
        
        if len(self.lixo) > 0:
            msg = f"Baralho: {len(self.baralho)}\nLixo: {carta_to_str(self.lixo[-1])}\n" + msg
        else:
            msg = f"Baralho: {len(self.baralho)}\nLixo: \n" + msg

        return msg



class Rodada:

    estados = [INICIO, PENSANDO, ESCOLHENDO_COMPRA, VOO, ESPERANDO_VOO, BATENDO, BATEU]

    def __init__(self, n_jogadores, i_primeiro_jogador=0):

        
        if i_primeiro_jogador not in range(0, n_jogadores):
            raise IndexError(f"Indice do primeiro_jogador inexistente. Valor máximo: {self.n_jogadores-1}")    
                    
        self.n_jogadores = n_jogadores
        self.jogadores = [Jogador("Jogador 1")] + [Jogador(f"Bot {x}") for x in range(1, self.n_jogadores)]
        self.primeiro_jogador = self.jogadores[i_primeiro_jogador]
        self.vez = self.primeiro_jogador
        self.ultima_vez = self.primeiro_jogador
        self.carta_presa = None
        self.jogos_jokers = []
        
        self.mesa = Mesa()


        self.machine = StateMachine(Rodada.estados, INICIO)

        self.machine.add_transition(self.iniciar, INICIO, ESCOLHENDO_COMPRA)

        self.machine.add_transition(self.comprar_do_baralho, ESCOLHENDO_COMPRA, PENSANDO)

        self.machine.add_transition(self.comprar_do_lixo, ESCOLHENDO_COMPRA, PENSANDO)

        self.machine.add_transition(self.bater_comprando_do_lixo, [ESPERANDO_VOO, ESCOLHENDO_COMPRA], BATENDO)

        self.machine.add_transition(self.passar_voo, ESPERANDO_VOO, PENSANDO)

        self.machine.add_transition(self.comprar_no_voo, ESPERANDO_VOO, VOO)

        self.machine.add_transition(self.baixar_jogo, VOO, VOO)

        self.machine.add_transition(self.adicionar_ao_jogo, VOO, VOO)

        self.machine.add_transition(self.cancelar_voo, VOO, ESPERANDO_VOO)

        self.machine.add_transition(self.bater, [PENSANDO, VOO], BATENDO)

        self.machine.add_transition(self.baixar_jogo, PENSANDO, PENSANDO)

        self.machine.add_transition(self.adicionar_ao_jogo, PENSANDO, PENSANDO)

        self.machine.add_transition(self.pegar_joker, PENSANDO, PENSANDO)

        self.machine.add_transition(self.descartar, PENSANDO, ESCOLHENDO_COMPRA)

        self.machine.add_transition(self.baixar_jogo_batendo, BATENDO, BATENDO)

        self.machine.add_transition(self.adicionar_ao_jogo_batendo, BATENDO, BATENDO)

        self.machine.add_transition(self.pegar_joker, BATENDO, BATENDO)

        self.machine.add_transition(self.descartar_batendo, BATENDO, BATEU)

        # self.machine.add_transition(self.retornar_ao_estado_anterior, BATENDO, TODOS) # * implementar

        self.machine.add_transition(self.checar_vitoria, [VOO, PENSANDO, BATENDO], BATEU)

    def iniciar(self):
        for _ in range(3):
            for jogador in self.jogadores:
                # compra de 3 em 3 a partir do primeiro jogador
                jogador.comprar(self.mesa.comprar_do_baralho())
                jogador.comprar(self.mesa.comprar_do_baralho())
                jogador.comprar(self.mesa.comprar_do_baralho())

    def comprar_do_baralho(self):
        if len(self.mesa.baralho) > 0:
            self.vez.comprar(self.mesa.comprar_do_baralho())
            return True
        return False

    def comprar_do_lixo(self):
        if self.mesa.lixo_compravel:
            self.carta_presa = self.mesa.comprar_do_lixo()
            self.vez.comprar(self.carta_presa)
            return True
        return False
   
    def bater_comprando_do_lixo(self):
        pass

    def passar_voo(self):
        return True
    
    def comprar_no_voo(self, jogador):
        if jogador not in self.jogadores:
            raise ValueError(f"{jogador} não é um jogador válido")
        
        self.ultima_vez = self.vez
        self.vez = jogador
        self.comprar_do_lixo()

    def bater_comprando_do_lixo(self):
        pass

    def baixar_jogo(self, cartas):
        for carta in cartas:
            if carta not in self.vez.mao:
                raise ValueError("Cartas selecionadas não pertencem ao jogador da vez.")
        
        if self.carta_presa != None and not self.carta_presa in cartas:
            return False
        
        if len(self.jogos_jokers) > 0 and not ('joker', 'joker') in cartas:
            return False
        
        if self.mesa.adicionar_jogo(cartas):
            for carta in cartas:
                self.vez.mao.remove(carta)
                # if carta[iVALOR] == 'joker':
                #     self.jogos_jokers.pop()
            self.carta_presa = None
            
            return True
        return False


    def adicionar_ao_jogo(self, jogo, cartas):

        for carta in cartas:
            if carta not in self.vez.mao:
                raise ValueError("Cartas selecionadas não pertencem ao jogador da vez.")
        
        if self.carta_presa != None and not self.carta_presa in cartas:
            return False
        
        if self.mesa.adicionar_ao_jogo(jogo, cartas):
            for carta in cartas:
                self.vez.mao.remove(carta)
            self.carta_presa = None
            
            return True
        return False

    def cancelar_voo(self):
        self.mesa.adicionar_ao_lixo(self.vez.mao.pop(self.vez.mao.index(self.carta_presa)))
        self.carta_presa = None
        self.vez = self.ultima_vez
        self.ultima_vez = None

    def bater(self):
        print("BATI !!!")

    def checar_vitoria(self):
            for jogador in self.jogadores:
                if len(jogador.mao) == 0:
                    self.vez = jogador
                    return True
            return False
    
    def pegar_joker(self, jogo):
        pass

    def descartar(self, carta):
        if carta not in self.vez.mao:
            raise ValueError("Carta selecionada para descarte não pertencem ao jogador da vez.")
        
        self.mesa.adicionar_ao_lixo(self.vez.mao.pop(self.vez.mao.index(carta)))

        self.passar_vez()

    def baixar_jogo_no_voo(self, cartas):
        if self.baixar_jogo(cartas):
            self.carta_presa = None
            self.vez = self.ultima_vez
            self.ultima_vez = None
            return True
        return False

    def baixar_jogo_batendo(self, cartas):
        pass

    def adicionar_ao_jogo_batendo(self, jogo, cartas):
        pass

    def pegar_joker(self, jogo):
        if ('joker', 'joker') not in jogo.cartas:
            print('joker not in jogo')
            return False
        
        if jogo.tipo == 'tri':
            return False

        valores_faltantes = None
        for i in range(len(jogo.cartas)-1):
            carta = jogo.cartas[i]
            proxima_carta = jogo.carta[i+1]
            if ('joker', 'joker') == proxima_carta:
                valores_faltantes.append(VALORES[VALORES.index(carta[iVALOR]) + 1])
                
        print(valores_faltantes)

        # carta_faltante = None
        # if valor_faltante != None:
        #     for carta in self.vez.mao:
        #         if valor_faltante == carta[iVALOR]:
        #             carta_faltante = carta
        #             break
        
        # if carta_faltante != None:
        #     jogo.cartas.remove(('joker', 'joker'))
        #     self.vez.mao.remove(carta_faltante)
        #     jogo.adicionar_cartas(carta_faltante)
        #     self.jogos_jokers.append(jogo)
        #     return True
        # return False


    def descartar_batendo(self, carta):
        pass

    def retornar_ao_estado_anterior(self, carta):
        pass

    def passar_vez(self):
        i = self.jogadores.index(self.vez)
        if i == self.n_jogadores - 1:
            i = 0
        else:
            i += 1
        self.ultima_vez = self.vez
        self.vez = self.jogadores[i]
    
    
    @property
    def n_cartas_baralho(self):
        return len(self.mesa.baralho)
    
    @property
    def n_cartas_lixo(self):
        return len(self.mesa.lixo)
    
    @property
    def pode_comprar_do_lixo(self):
        return self.mesa.lixo_compravel and (self.n_cartas_lixo > 0)
    
    def __str__(self):
        msg =  f"Last state: {self.machine.last_state}\nState: {self.machine.current_state}\nVez: {self.vez.nome}\n{self.mesa}\n"
        for j in self.jogadores:
            msg += str(j)
        return msg


if __name__ == "__main__":

    n = int(input("Quantos jogadores? "))
    rodada1 = Rodada(n)
    ans = None
    rodada1.machine.iniciar()

    while ans != "f" and not rodada1.machine.in_bateu():
        
        print(rodada1)
        print('c = comprar_do_baralho, l = comprar_do_lixo, d = descartar carta, b... = baixar jogo, a(jogo),(cartas) = adicionar ao jogo, f = fim')

        if rodada1.vez == rodada1.jogadores[0]:
            try:
                ans = input()
                if len(ans) > 0:
                    if ans[0] == 'b':
                        cartas = []
                        for indice in ans[1:]:
                            indice = int(indice)
                            cartas.append(rodada1.vez.mao[indice])
                        print(rodada1.machine.baixar_jogo(cartas))
                        rodada1.machine.checar_vitoria()
                    if ans[0] == 'd' and len(ans) == 2:
                        indice = int(ans[1])
                        rodada1.machine.descartar(rodada1.vez.mao[indice])
                        rodada1.machine.checar_vitoria()
                    if ans[0] == 'a' and ',' in ans and len(ans) > 3:
                        jogo = rodada1.mesa.jogos[int(ans[1])]

                        cartas = []
                        for indice in ans.split(',')[1]:
                            indice = int(indice)
                            cartas.append(rodada1.vez.mao[indice])

                        print(rodada1.machine.adicionar_ao_jogo(jogo, cartas))
                        rodada1.machine.checar_vitoria()

                    if ans == 'c':
                        rodada1.machine.comprar_do_baralho()
                    if ans == 'l':
                        rodada1.machine.comprar_do_lixo()

                    if ans[0] == 'p' and len(ans) == 2:
                        rodada1.machine.pegar_joker(rodada1.mesa.jogos[int(ans[1])])

            except Exception as erro:
                print(erro)
        else:
            # Bot play
            rodada1.machine.comprar_do_baralho()
            melhor_jogo = bot_avalia_jogos(rodada1.vez.mao)
            
            while melhor_jogo != None:
                rodada1.machine.baixar_jogo(melhor_jogo)
                melhor_jogo = bot_avalia_jogos(rodada1.vez.mao)
            
            rodada1.machine.checar_vitoria()

            melhor_jogo, melhor_cartas = bot_avalia_adicionar_aos_jogos(rodada1.mesa.jogos, rodada1.vez.mao)
            
            while melhor_jogo != None:
                rodada1.machine.adicionar_ao_jogo(melhor_jogo, melhor_cartas)
                melhor_jogo, melhor_cartas = bot_avalia_adicionar_aos_jogos(rodada1.mesa.jogos, rodada1.vez.mao)
            
            rodada1.machine.checar_vitoria()

            maior_valor = 0
            maior_carta = None
            for carta in rodada1.vez.mao:
                if pontos_carta(carta) > maior_valor:
                    maior_carta = carta
                    maior_valor = pontos_carta(carta)

            rodada1.machine.descartar(maior_carta)
            rodada1.machine.checar_vitoria()



