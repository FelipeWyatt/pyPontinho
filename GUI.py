import pygame
from pygame.locals import *
from sys import exit
from pontinho_v2 import *

# Spades: U+2660 (♠)
# Hearts: U+2665 (♥)
# Diamonds: U+2666 (♦)
# Clubs: U+2663 (♣) 
SIMBOLOS = {'Paus':'\u2663', 'Copas':'\u2665', 'Espadas':'\u2660', 'Ouros':'\u2666'}

# font1 = pygame.font.SysFont('freesanbold.ttf', 35)
print(pygame.font.get_fonts())
pygame.font.init()

class DesenhoCarta:
    
    largura = 30
    altura = 42
    velocidade = 0.2
    font1 = pygame.font.SysFont('arial', int(altura/2))

    def __init__(self, surface, carta, x, y, virada):
        self.naipe = carta[iNAIPE]
        self.valor = carta[iVALOR]
        self.surface = surface
        self.x = x
        self.y = y
        self.x_alvo = self.x
        self.y_alvo = self.y
        self.virada = virada
        self.selecionada = False
        self.cor = (0,0,0) if self.naipe in ['Paus', 'Espadas'] else (200, 0, 0)
        self.desenha()


    def desenha(self):
        if abs(self.x_alvo - self.x) > 1:
            self.x += (self.x_alvo - self.x)*DesenhoCarta.velocidade
        if abs(self.y_alvo - self.y) > 1:
            self.y += (self.y_alvo - self.y)*DesenhoCarta.velocidade
        
        # carta
        pygame.draw.rect(self.surface, (250, 250, 250), [self.x - DesenhoCarta.largura/2, self.y - DesenhoCarta.altura/2, DesenhoCarta.largura, DesenhoCarta.altura], 0, 2)
        # borda
        pygame.draw.rect(self.surface, (0, 0, 0), [self.x - DesenhoCarta.largura/2, self.y - DesenhoCarta.altura/2, DesenhoCarta.largura, DesenhoCarta.altura], 1, 2)

        # Número
        text1 = DesenhoCarta.font1.render(str(self.valor), True, self.cor)
        textRect1 = text1.get_rect()
        textRect1.center = (self.x - DesenhoCarta.largura/4, self.y - DesenhoCarta.altura/4.5)

        # naipe
        text2 = DesenhoCarta.font1.render(SIMBOLOS[self.naipe], True, self.cor)
        textRect2 = text2.get_rect()
        textRect2.center = (self.x - DesenhoCarta.largura/5 , self.y + DesenhoCarta.altura/5)
                
        self.surface.blit(text1, textRect1)
        self.surface.blit(text2, textRect2)

        if self.selecionada:

            pygame.draw.rect(self.surface, (250, 250, 0), [self.x - DesenhoCarta.largura/2 - 1, self.y - DesenhoCarta.altura/2 - 1, DesenhoCarta.largura + 2, DesenhoCarta.altura + 2], 2, 2)
        
    def seleciona(self):
        self.selecionada = True

    def deselecionar(self):
        self.selecionada = False

    def inverte_selecionada(self):
        self.selecionada = not self.selecionada

    def define_pos_alvo(self, x_alvo, y_alvo):
        self.x_alvo = x_alvo
        self.y_alvo = y_alvo

    def dentro(self, x, y):
        return abs(x - self.x) < (DesenhoCarta.largura/2) and abs(y - self.y) < (DesenhoCarta.altura/2)
        

class DesenhoMao:

    separacao = DesenhoCarta.largura + 2

    def __init__(self, surface, cartas, x, y):
        self.surface = surface
        self.cartas = cartas
        self.x = x
        self.y = y
        
        for i, carta in enumerate(self.cartas):
            carta.define_pos_alvo(self.x + i*DesenhoMao.separacao, self.y)
    
    def desenha(self):
        for i, carta in enumerate(self.cartas):
            carta.define_pos_alvo(self.x + i*DesenhoMao.separacao, self.y)
            carta.desenha()

    def define_pos(self, x, y):
        self.x = x
        self.y = y

ALTURA_TELA = 600
LARGURA_TELA = 600

if __name__ == "__main__":

    pygame.init()
    background = pygame.display.set_mode((LARGURA_TELA,ALTURA_TELA))

    # Ícone janela
    pygame.display.set_caption('Pontinho')
    icon_img = pygame.image.load('queen card icon.png')
    pygame.display.set_icon(icon_img)

    clock = pygame.time.Clock() 

    # Rodada
    
    n = 4 # int(input("Quantos jogadores? "))
    rodada1 = Rodada(n)
    rodada1.machine.iniciar()

    cartas1 = [DesenhoCarta(background, (str(x), 'Copas'), 0, 0, True) for x in range(2, 9)]
    mao1 = DesenhoMao(background, cartas1, 200, 200)

    running = True

    while running:
        mouse_x, mouse_y = pygame.mouse.get_pos()  # gets mouse x,y coordinates

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                exit()

            if event.type == MOUSEBUTTONDOWN:
        
                # returns true when mouse left button is clicked
                if event.button == 1:  
                    for carta in mao1.cartas:
                        if carta.dentro(mouse_x, mouse_y):
                            carta.inverte_selecionada()
                    # mao1.define_pos(mouse_x, mouse_y)
            
        # background.blit(bg_img, (0,0))
        background.fill((53, 149, 77))  
        



        
        mao1.desenha()

        pygame.display.flip()

        clock.tick(60)  # Limit the frame rate

