import os
import sys
import random

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pygame

from jogo_da_velha import criar_board, faz_movimento, get_input_valido, \
    print_board, verifica_ganhador, verica_movimento

from minimax import movimento_ia, get_posicoes

try:
    pygame.mixer.init()
    pygame.mixer.music.load('musica.mp3')
    pygame.mixer.music.play()
except:
    pass

pygame.font.init()

def movimentoIA_facil(board, jogador):
    posicoes = get_posicoes(board)
    escolha = random.choice(posicoes)
    faz_movimento(board, escolha[0], escolha[1], jogador)

def movimentoIA_medio(board, jogador):
    if random.random() < 0.5:
        i, j = movimento_ia(board, jogador)
        faz_movimento(board, i, j, jogador)
    else:
        movimentoIA_facil(board, jogador)

def draw_board(win, board):
    tamanho = 200

    for i in range(1, 3):
        pygame.draw.line(win, (219, 112, 147), (0, i * tamanho), (600, i * tamanho), 4)
        pygame.draw.line(win, (219, 112, 147), (i * tamanho, 0), (i * tamanho, 600), 4)

    for i in range(3):
        for j in range(3):
            if board[i][j] != " ":
                font = pygame.font.SysFont('comicsans', 110)
                x = j * tamanho + (tamanho - font.size(board[i][j])[0]) / 2
                y = i * tamanho + (tamanho - font.size(board[i][j])[1]) / 2
                cor = (199, 21, 133) if board[i][j] == "X" else (147, 112, 219)
                text = font.render(board[i][j], 1, cor)
                win.blit(text, (x, y))

def redraw_window(win, board, dificuldade_label=""):
    win.fill((255, 182, 193))
    draw_board(win, board)

    if dificuldade_label:
        font_hud = pygame.font.SysFont('comicsans', 28)
        texto = font_hud.render(f"Dificuldade: {dificuldade_label}", 1, (199, 21, 133))
        win.blit(texto, (10, 10))

def tela_selecao(win):
    font_sel = pygame.font.SysFont('comicsans', 40)
    font_tit = pygame.font.SysFont('comicsans', 55)

    while True:
        win.fill((255, 182, 193))

        titulo = font_tit.render("Jogo da Velha", 1, (199, 21, 133))
        win.blit(titulo, (600 // 2 - titulo.get_width() // 2, 80))

        instrucao = font_sel.render("Escolha a dificuldade:", 1, (150, 50, 100))
        win.blit(instrucao, (600 // 2 - instrucao.get_width() // 2, 190))

        op1 = font_sel.render("[1] Facil", 1, (60, 179, 113))
        op2 = font_sel.render("[2] Medio", 1, (255, 140, 0))
        op3 = font_sel.render("[3] Dificil", 1, (199, 21, 133))

        win.blit(op1, (600 // 2 - op1.get_width() // 2, 280))
        win.blit(op2, (600 // 2 - op2.get_width() // 2, 350))
        win.blit(op3, (600 // 2 - op3.get_width() // 2, 420))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None, None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 1, "Facil"
                elif event.key == pygame.K_2:
                    return 2, "Medio"
                elif event.key == pygame.K_3:
                    return 3, "Dificil"

def main():
    win = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Jogo da Velha")

    while True:
        dificuldade, dificuldade_label = tela_selecao(win)

        if dificuldade is None:
            return

        board = criar_board()
        redraw_window(win, board, dificuldade_label)
        pygame.display.update()

        jogador = 0
        ganhador = verifica_ganhador(board)

        while not ganhador:
            i = None
            j = None
            print_board(board)

            if jogador == 0:
                jogou = False
                while not jogou:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            return
                        elif event.type == pygame.MOUSEBUTTONUP:
                            pos = pygame.mouse.get_pos()
                            i = int(pos[1] / 200)
                            j = int(pos[0] / 200)
                            jogou = True
            else:
                if dificuldade == 1:
                    movimentoIA_facil(board, jogador)
                    i, j = -1, -1
                elif dificuldade == 2:
                    movimentoIA_medio(board, jogador)
                    i, j = -1, -1
                else:
                    i, j = movimento_ia(board, jogador)

            if i == -1:
                jogador = (jogador + 1) % 2
            elif verica_movimento(board, i, j):
                faz_movimento(board, i, j, jogador)
                jogador = (jogador + 1) % 2

            ganhador = verifica_ganhador(board)
            redraw_window(win, board, dificuldade_label)
            pygame.display.update()

        font_res = pygame.font.SysFont('comicsans', 60)
        font_sub = pygame.font.SysFont('comicsans', 30)

        if ganhador == "EMPATE":
            msg = font_res.render("EMPATE!", 1, (150, 50, 100))
        else:
            msg = font_res.render(f"{ganhador} GANHOU!", 1, (199, 21, 133))

        sub = font_sub.render("R = jogar de novo  |  Q = sair", 1, (150, 50, 100))

        redraw_window(win, board, dificuldade_label)
        win.blit(msg, (600 // 2 - msg.get_width() // 2, 230))
        win.blit(sub, (600 // 2 - sub.get_width() // 2, 310))
        pygame.display.update()

        esperando = True
        while esperando:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        esperando = False
                    elif event.key == pygame.K_q:
                        return

main()