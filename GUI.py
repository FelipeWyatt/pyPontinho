import sys
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QFrame, QLabel)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

from pontinho_v2 import *

class CardWidget(QWidget):
    """
    Um widget customizado para exibir uma única carta de baralho.
    Ele mostra o valor e o naipe da carta.
    """
    def __init__(self, carta, parent=None):
        super().__init__(parent)

        self.suit = carta[iNAIPE]
        self.rank = carta[iVALOR]

        # Dicionário para mapear naipes para símbolos e cores
        suit_map = {
            'Paus': ('♣', 'black'),
            'Ouros': ('♦', 'red'),
            'Copas': ('♥', 'red'),
            'Espadas': ('♠', 'black')
        }
        
        symbol, color = suit_map[self.suit]

        self.initUI(symbol, color)

    def initUI(self, symbol, color):
        """Inicializa a interface da carta."""
        self.setFixedSize(50, 70) # Define um tamanho fixo para a carta

        # Layout interno para a carta
        layout = QVBoxLayout()
        
        # Labels para valor e naipe
        rank_label = QLabel(self.rank)
        rank_label.setFont(QFont('Arial', 18, QFont.Bold))
        rank_label.setAlignment(Qt.AlignCenter)
        
        suit_label = QLabel(symbol)
        suit_label.setFont(QFont('Arial', 24))
        suit_label.setAlignment(Qt.AlignCenter)

        layout.addWidget(rank_label)
        layout.addWidget(suit_label)
        
        self.setLayout(layout)

        # Estilização da carta usando CSS-like syntax
        self.setStyleSheet(f"""
            CardWidget {{
                background-color: white;
                border: 1px solid black;
                border-radius: 8px;
                color: {color};
            }}
        """)


class CardGameGUI(QMainWindow):
    """
    Janela principal da aplicação do jogo de cartas.
    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Mesa de Jogo de Cartas')
        self.setGeometry(100, 100, 800, 600) # Posição x, y, largura, altura

        # Define o widget central e o layout principal
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout vertical principal para empilhar a mesa e a mão de cartas
        self.main_layout = QVBoxLayout(central_widget)

        self.init_game_table()
        self.init_player_hand()

    def init_game_table(self):
        """Cria a área da mesa de jogo (o quadrado verde)."""
        table_area = QFrame()
        table_area.setFrameShape(QFrame.StyledPanel)
        
        # Define a cor de fundo para um verde-escuro, similar a feltro
        table_area.setStyleSheet("background-color: #35654d;") 
        
        # Adiciona a mesa ao layout principal
        self.main_layout.addWidget(table_area)

    def init_player_hand(self):
        """Cria a área que exibe as cartas do jogador na base."""
        # Container para a mão de cartas com um layout horizontal
        hand_container = QWidget()
        hand_layout = QHBoxLayout()
        
        # Define uma altura máxima para a área da mão
        hand_container.setFixedHeight(150)
        
        rodada1 = Rodada(4)
        rodada1.machine.iniciar()

        # Adiciona espaçadores para centralizar as cartas
        hand_layout.addStretch()
        
        for card_ in rodada1.vez.mao:
            card = CardWidget(card_)
            hand_layout.addWidget(card)
        
        # Adiciona outro espaçador no final
        hand_layout.addStretch()

        hand_container.setLayout(hand_layout)
        
        # Adiciona o container da mão ao layout principal
        self.main_layout.addWidget(hand_container)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    game_window = CardGameGUI()
    game_window.show()
    sys.exit(app.exec_())