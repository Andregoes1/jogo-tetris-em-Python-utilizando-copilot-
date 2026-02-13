import pygame
import random
import sys

pygame.init()

SCREEN_WIDTH = 300
SCREEN_HEIGHT = 600
GRID_SIZE = 30
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
FPS = 10

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)
RED = (255, 0, 0)

TETRIMINOS = [
    [[1, 1, 1, 1]],  
    [[1, 1], [1, 1]],  
    [[0, 1, 1], [1, 1, 0]],  
    [[1, 1, 0], [0, 1, 1]],  
    [[1, 0, 0], [1, 1, 1]],  
    [[0, 0, 1], [1, 1, 1]],  
    [[0, 1, 0], [1, 1, 1]],  
]

COLORS = [CYAN, BLUE, GREEN, RED, ORANGE, YELLOW, PURPLE]

class Tetris:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Tetris")
        self.clock = pygame.time.Clock()
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.score = 0
        self.game_over = False

    def new_piece(self):
        piece = random.choice(TETRIMINOS)
        color = random.choice(COLORS)
        return {"shape": piece, "x": GRID_WIDTH // 2, "y": 0, "color": color}

    def draw_grid(self):
        self.screen.fill(BLACK)
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                if self.grid[y][x]:
                    pygame.draw.rect(self.screen, self.grid[y][x], 
                                   (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(self.screen, WHITE, 
                               (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE), 1)

    def draw_piece(self, piece):
        for y, row in enumerate(piece["shape"]):
            for x, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, piece["color"],
                                   ((piece["x"] + x) * GRID_SIZE, (piece["y"] + y) * GRID_SIZE, 
                                    GRID_SIZE, GRID_SIZE))

    def collision(self, piece, offset_x=0, offset_y=0):
        for y, row in enumerate(piece["shape"]):
            for x, cell in enumerate(row):
                if cell:
                    new_x = piece["x"] + x + offset_x
                    new_y = piece["y"] + y + offset_y
                    if new_x < 0 or new_x >= GRID_WIDTH or new_y >= GRID_HEIGHT:
                        return True
                    if new_y >= 0 and self.grid[new_y][new_x]:
                        return True
        return False

    def place_piece(self, piece):
        for y, row in enumerate(piece["shape"]):
            for x, cell in enumerate(row):
                if cell:
                    if piece["y"] + y >= 0:
                        self.grid[piece["y"] + y][piece["x"] + x] = piece["color"]
        self.clear_lines()

    def clear_lines(self):
        lines_to_clear = [y for y in range(GRID_HEIGHT) if all(self.grid[y])]
        for y in lines_to_clear:
            del self.grid[y]
            self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
            self.score += 10

    def run(self):
        fall_time = 0
        while not self.game_over:
            fall_time += 1
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT and not self.collision(self.current_piece, -1):
                        self.current_piece["x"] -= 1
                    if event.key == pygame.K_RIGHT and not self.collision(self.current_piece, 1):
                        self.current_piece["x"] += 1

            if fall_time >= 2:
                if not self.collision(self.current_piece, 0, 1):
                    self.current_piece["y"] += 1
                else:
                    self.place_piece(self.current_piece)
                    self.current_piece = self.new_piece()
                    if self.collision(self.current_piece):
                        self.game_over = True
                fall_time = 0

            self.draw_grid()
            self.draw_piece(self.current_piece)
            pygame.display.flip()

if __name__ == "__main__":
    game = Tetris()
    game.run()
    pygame.quit()
    sys.exit()