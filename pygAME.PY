import pygame
import numpy as np
import sys


pygame.init()


SIZE_OF_BOARD = 700
SYMBOL_SIZE = (SIZE_OF_BOARD / 3 - SIZE_OF_BOARD / 8) / 2
SYMBOL_THICKNESS = 10  # Adjusted for Pygame
SYMBOL_X_COLOR = (205, 42, 31)  # RGB for #CD2A1F
SYMBOL_O_COLOR = (83, 167, 14)  # RGB for #53A70E
GREEN_COLOR = (83, 167, 14)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
BLACK = (0, 0, 0)


FONT_LARGE = pygame.font.SysFont("Arial", 50, bold=True)
FONT_MEDIUM = pygame.font.SysFont("Arial", 35, bold=True)
FONT_SMALL = pygame.font.SysFont("Arial", 25, bold=True)

class TicTacToe:
    def __init__(self):
        
        self.screen = pygame.display.set_mode((SIZE_OF_BOARD, SIZE_OF_BOARD), pygame.RESIZABLE)
        pygame.display.set_caption('Tic-Tac-Toe')
        self.clock = pygame.time.Clock()
        
        self.initialize_board()
        self.player_X_turns = True
        self.board_status = np.zeros((3, 3))
        
        self.player_X_starts = True
        self.reset_board = False
        self.gameover = False
        self.tie = False
        self.X_wins = False
        self.O_wins = False
        
        
        self.score_incremented = False
        
        self.X_score = 0
        self.O_score = 0
        self.tie_score = 0

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.VIDEORESIZE:
                    
                    self.screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
                    self.update_sizes(event.w, event.h)
                    self.draw()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos)
            
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

    def update_sizes(self, width, height):
        
        global SIZE_OF_BOARD, SYMBOL_SIZE
        SIZE_OF_BOARD = min(width, height)  
        SYMBOL_SIZE = (SIZE_OF_BOARD / 3 - SIZE_OF_BOARD / 8) / 2

    def initialize_board(self):
        self.screen.fill(WHITE)
        
        for i in range(1, 3):
            # Vertical lines
            pygame.draw.line(self.screen, BLACK, (i * SIZE_OF_BOARD // 3, 0), (i * SIZE_OF_BOARD // 3, SIZE_OF_BOARD), 5)
            # Horizontal lines
            pygame.draw.line(self.screen, BLACK, (0, i * SIZE_OF_BOARD // 3), (SIZE_OF_BOARD, i * SIZE_OF_BOARD // 3), 5)

    def draw(self):
        if not self.reset_board:
            self.initialize_board()
            
            for i in range(3):
                for j in range(3):
                    if self.board_status[i][j] == -1:
                        self.draw_X((i, j))
                    elif self.board_status[i][j] == 1:
                        self.draw_O((i, j))
        else:
            self.display_gameover()

    def draw_O(self, logical_position):
        grid_position = self.convert_logical_to_grid_position(logical_position)
        pygame.draw.circle(self.screen, SYMBOL_O_COLOR, grid_position, int(SYMBOL_SIZE), SYMBOL_THICKNESS)

    def draw_X(self, logical_position):
        grid_position = self.convert_logical_to_grid_position(logical_position)
        offset = int(SYMBOL_SIZE)
        pygame.draw.line(self.screen, SYMBOL_X_COLOR, (grid_position[0] - offset, grid_position[1] - offset),
                         (grid_position[0] + offset, grid_position[1] + offset), SYMBOL_THICKNESS)
        pygame.draw.line(self.screen, SYMBOL_X_COLOR, (grid_position[0] - offset, grid_position[1] + offset),
                         (grid_position[0] + offset, grid_position[1] - offset), SYMBOL_THICKNESS)

    def display_gameover(self):
        self.screen.fill(WHITE)
        
        
        if not self.score_incremented:
            if self.X_wins:
                self.X_score += 1
            elif self.O_wins:
                self.O_score += 1
            else:
                self.tie_score += 1
            self.score_incremented = True
        
        if self.X_wins:
            text = 'Winner: Player 1 (X)'
            color = SYMBOL_X_COLOR
        elif self.O_wins:
            text = 'Winner: Player 2 (O)'
            color = SYMBOL_O_COLOR
        else:
            text = 'It\'s a tie'
            color = GRAY
        
        
        winner_text = FONT_LARGE.render(text, True, color)
        self.screen.blit(winner_text, (SIZE_OF_BOARD // 2 - winner_text.get_width() // 2, SIZE_OF_BOARD // 4))
        
        
        scores_text = FONT_MEDIUM.render("Scores", True, GREEN_COLOR)
        self.screen.blit(scores_text, (SIZE_OF_BOARD // 2 - scores_text.get_width() // 2, SIZE_OF_BOARD // 2 - 50))
        
        score_details = f'Player 1 (X): {self.X_score}\nPlayer 2 (O): {self.O_score}\nTie: {self.tie_score}'
        score_lines = score_details.split('\n')
        y_offset = SIZE_OF_BOARD // 2
        for line in score_lines:
            score_text = FONT_SMALL.render(line, True, GREEN_COLOR)
            self.screen.blit(score_text, (SIZE_OF_BOARD // 2 - score_text.get_width() // 2, y_offset))
            y_offset += 30
        
        
        play_again_text = FONT_SMALL.render("Click to play again", True, GRAY)
        self.screen.blit(play_again_text, (SIZE_OF_BOARD // 2 - play_again_text.get_width() // 2, SIZE_OF_BOARD - 50))

    def convert_logical_to_grid_position(self, logical_position):
        logical_position = np.array(logical_position, dtype=int)
        return ((SIZE_OF_BOARD // 3) * logical_position + SIZE_OF_BOARD // 6).astype(int)

    def convert_grid_to_logical_position(self, grid_position):
        grid_position = np.array(grid_position)
        logical = (grid_position // (SIZE_OF_BOARD // 3)).astype(int)
        if np.any(logical < 0) or np.any(logical > 2):
            return None
        return logical

    def is_grid_occupied(self, logical_position):
        return self.board_status[logical_position[0]][logical_position[1]] != 0

    def is_winner(self, player):
        player_val = -1 if player == 'X' else 1
        
        
        for i in range(3):
            if np.all(self.board_status[i] == player_val) or np.all(self.board_status[:, i] == player_val):
                return True
        
       
        if np.all(np.diag(self.board_status) == player_val) or np.all(np.diag(np.fliplr(self.board_status)) == player_val):
            return True
        
        return False

    def is_tie(self):
        return np.all(self.board_status != 0)

    def is_gameover(self):
        self.X_wins = self.is_winner('X')
        if not self.X_wins:
            self.O_wins = self.is_winner('O')
        if not self.O_wins:
            self.tie = self.is_tie()
        
        gameover = self.X_wins or self.O_wins or self.tie
        
        if self.X_wins:
            print('X wins')
        if self.O_wins:
            print('O wins')
        if self.tie:
            print('It\'s a tie')
        
        return gameover

    def play_again(self):
        self.initialize_board()
        self.player_X_starts = not self.player_X_starts
        self.player_X_turns = self.player_X_starts
        self.board_status = np.zeros((3, 3))
        self.gameover = False
        self.tie = False
        self.X_wins = False
        self.O_wins = False
        self.score_incremented = False  # Reset the flag

    def handle_click(self, pos):
        logical_position = self.convert_grid_to_logical_position(pos)
        if logical_position is None:
            return
        
        if not self.reset_board:
            if self.player_X_turns:
                if not self.is_grid_occupied(logical_position):
                    self.draw_X(logical_position)
                    self.board_status[logical_position[0]][logical_position[1]] = -1
                    self.player_X_turns = False
            else:
                if not self.is_grid_occupied(logical_position):
                    self.draw_O(logical_position)
                    self.board_status[logical_position[0]][logical_position[1]] = 1
                    self.player_X_turns = True
            
            if self.is_gameover():
                self.reset_board = True
        else:
            self.play_again()
            self.reset_board = False


if __name__ == "__main__":
    game = TicTacToe()
    game.run()
