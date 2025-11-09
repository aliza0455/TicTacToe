import pygame
import sys
import time
import tictactoe as ttt

pygame.init()
size = width, height = 600, 400

# Colors
black = (0, 0, 0)
white = (255, 255, 255)
grid_color = (255, 255, 0)
x_color = (160, 32, 240)       # Purple for X
o_color = (255, 105, 180)      # Pink for O
title_color = (0, 255, 127)    # Spring green for title
button_color = (135, 206, 250) # Light sky blue for buttons

screen = pygame.display.set_mode(size)
mediumFont = pygame.font.Font("OpenSans-Regular.ttf", 28)
largeFont = pygame.font.Font("OpenSans-Regular.ttf", 40)
moveFont = pygame.font.Font("OpenSans-Regular.ttf", 60)

user = None
board = ttt.initial_state()
ai_turn = False

tile_size = 100
tile_origin = (width / 2 - 1.5 * tile_size, height / 2 - 1.5 * tile_size)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    screen.fill(black)

    if user is None:
        # Title
        title = largeFont.render("Play Tic-Tac-Toe", True, title_color)
        titleRect = title.get_rect(center=(width / 2, 50))
        screen.blit(title, titleRect)

        # Buttons
        playXButton = pygame.Rect(width / 8, height / 2, width / 4, 50)
        playX = mediumFont.render("Play as X", True, black)
        playXRect = playX.get_rect(center=playXButton.center)
        pygame.draw.rect(screen, button_color, playXButton)
        screen.blit(playX, playXRect)

        playOButton = pygame.Rect(5 * width / 8, height / 2, width / 4, 50)
        playO = mediumFont.render("Play as O", True, black)
        playORect = playO.get_rect(center=playOButton.center)
        pygame.draw.rect(screen, button_color, playOButton)
        screen.blit(playO, playORect)

        click, _, _ = pygame.mouse.get_pressed()
        if click == 1:
            mouse = pygame.mouse.get_pos()
            if playXButton.collidepoint(mouse):
                time.sleep(0.2)
                user = ttt.X
            elif playOButton.collidepoint(mouse):
                time.sleep(0.2)
                user = ttt.O

    else:
        # Draw grid lines
        for i in range(1, 3):
            pygame.draw.line(screen, grid_color,
                             (tile_origin[0], tile_origin[1] + i * tile_size),
                             (tile_origin[0] + 3 * tile_size, tile_origin[1] + i * tile_size), 5)
            pygame.draw.line(screen, grid_color,
                             (tile_origin[0] + i * tile_size, tile_origin[1]),
                             (tile_origin[0] + i * tile_size, tile_origin[1] + 3 * tile_size), 5)

        # Draw board moves
        tiles = []
        for i in range(3):
            row = []
            for j in range(3):
                rect = pygame.Rect(
                    tile_origin[0] + j * tile_size,
                    tile_origin[1] + i * tile_size,
                    tile_size, tile_size
                )
                if board[i][j] != ttt.EMPTY:
                    color = x_color if board[i][j] == ttt.X else o_color
                    move = moveFont.render(board[i][j], True, color)
                    moveRect = move.get_rect(center=rect.center)
                    screen.blit(move, moveRect)
                row.append(rect)
            tiles.append(row)

        game_over = ttt.terminal(board)
        current_player = ttt.player(board)

        if game_over:
            winner = ttt.winner(board)
            title_text = f"Game Over: {winner} wins." if winner else "Game Over: Tie."
        elif user == current_player:
            title_text = f"Your turn ({user})"
        else:
            title_text = "Computer thinking..."

        title = largeFont.render(title_text, True, title_color)
        titleRect = title.get_rect(center=(width / 2, 30))
        screen.blit(title, titleRect)

        if user != current_player and not game_over:
            if ai_turn:
                time.sleep(0.5)
                move = ttt.minimax(board)
                board = ttt.result(board, move)
                ai_turn = False
            else:
                ai_turn = True

        click, _, _ = pygame.mouse.get_pressed()
        if click == 1 and user == current_player and not game_over:
            mouse = pygame.mouse.get_pos()
            for i in range(3):
                for j in range(3):
                    if board[i][j] == ttt.EMPTY and tiles[i][j].collidepoint(mouse):
                        board = ttt.result(board, (i, j))

        if game_over:
            againButton = pygame.Rect(width / 3, height - 65, width / 3, 50)
            again = mediumFont.render("Play Again", True, black)
            againRect = again.get_rect(center=againButton.center)
            pygame.draw.rect(screen, button_color, againButton)
            screen.blit(again, againRect)
            click, _, _ = pygame.mouse.get_pressed()
            if click == 1:
                mouse = pygame.mouse.get_pos()
                if againButton.collidepoint(mouse):
                    time.sleep(0.2)
                    user = None
                    board = ttt.initial_state()
                    ai_turn = False

    pygame.display.flip()