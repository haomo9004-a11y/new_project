import pygame
import random


WINDOW_WIDTH = 300
WINDOW_HEIGHT = 600
BLOCK_SIZE = 30
COLS = WINDOW_WIDTH // BLOCK_SIZE
ROWS = WINDOW_HEIGHT // BLOCK_SIZE

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (30, 30, 30)
LIGHT_GRAY = (80, 80, 80)
CYAN = (0, 255, 255)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
PURPLE = (160, 32, 240)
RED = (255, 0, 0)


SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]],  # L
    [[1, 1, 0], [0, 1, 1]],  # S
    [[0, 1, 1], [1, 1, 0]],  # Z
]

SHAPE_COLORS = [CYAN, YELLOW, PURPLE, BLUE, ORANGE, GREEN, RED]


class Piece:
    def __init__(self, x, y, shape, color):
        self.x = x
        self.y = y
        self.shape = shape
        self.color = color

    @property
    def width(self):
        return len(self.shape[0])

    @property
    def height(self):
        return len(self.shape)

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]


def create_grid(locked_positions):
    grid = [[BLACK for _ in range(COLS)] for _ in range(ROWS)]
    for (x, y), color in locked_positions.items():
        if 0 <= y < ROWS and 0 <= x < COLS:
            grid[y][x] = color
    return grid


def valid_space(piece, grid):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                new_x = piece.x + x
                new_y = piece.y + y
                if new_x < 0 or new_x >= COLS or new_y >= ROWS:
                    return False
                if new_y >= 0 and grid[new_y][new_x] != BLACK:
                    return False
    return True


def check_lost(locked_positions):
    for (_, y) in locked_positions.keys():
        if y < 0:
            return True
    return False


def get_new_piece():
    index = random.randrange(len(SHAPES))
    shape = SHAPES[index]
    color = SHAPE_COLORS[index]
    x = COLS // 2 - len(shape[0]) // 2
    y = -2
    return Piece(x, y, shape, color)


def clear_rows(grid, locked_positions):
    cleared = 0
    for y in range(ROWS - 1, -1, -1):
        if BLACK not in grid[y]:
            cleared += 1
            for x in range(COLS):
                try:
                    del locked_positions[(x, y)]
                except KeyError:
                    continue
    if cleared > 0:
        new_locked = {}
        for (x, y), color in locked_positions.items():
            new_y = y + cleared if y < ROWS else y
            new_locked[(x, new_y)] = color
        locked_positions.clear()
        locked_positions.update(new_locked)
    return cleared


def draw_grid(surface):
    for x in range(COLS):
        pygame.draw.line(
            surface, LIGHT_GRAY, (x * BLOCK_SIZE, 0), (x * BLOCK_SIZE, WINDOW_HEIGHT)
        )
    for y in range(ROWS):
        pygame.draw.line(
            surface, LIGHT_GRAY, (0, y * BLOCK_SIZE), (WINDOW_WIDTH, y * BLOCK_SIZE)
        )


def draw_window(surface, grid, score):
    surface.fill(GRAY)
    for y in range(ROWS):
        for x in range(COLS):
            color = grid[y][x]
            if color != BLACK:
                pygame.draw.rect(
                    surface,
                    color,
                    (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE),
                )
    draw_grid(surface)
    font = pygame.font.SysFont("arial", 24)
    score_label = font.render(f"Score: {score}", True, WHITE)
    surface.blit(score_label, (10, 10))
    pygame.display.update()


def main():
    pygame.init()
    pygame.display.set_caption("Tetris")
    surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    clock = pygame.time.Clock()

    locked_positions = {}
    current_piece = get_new_piece()
    next_piece = get_new_piece()
    fall_time = 0
    fall_speed = 0.5
    score = 0
    running = True

    while running:
        grid = create_grid(locked_positions)
        fall_time += clock.get_rawtime()
        clock.tick()

        if fall_time / 1000 >= fall_speed:
            fall_time = 0
            current_piece.y += 1
            if not valid_space(current_piece, grid):
                current_piece.y -= 1
                for y, row in enumerate(current_piece.shape):
                    for x, cell in enumerate(row):
                        if cell:
                            locked_positions[(current_piece.x + x, current_piece.y + y)] = current_piece.color
                current_piece = next_piece
                next_piece = get_new_piece()
                cleared = clear_rows(grid, locked_positions)
                if cleared:
                    score += cleared * 100
                if check_lost(locked_positions):
                    running = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    current_piece.x -= 1
                    if not valid_space(current_piece, grid):
                        current_piece.x += 1
                elif event.key == pygame.K_RIGHT:
                    current_piece.x += 1
                    if not valid_space(current_piece, grid):
                        current_piece.x -= 1
                elif event.key == pygame.K_DOWN:
                    current_piece.y += 1
                    if not valid_space(current_piece, grid):
                        current_piece.y -= 1
                elif event.key == pygame.K_UP:
                    original_shape = [row[:] for row in current_piece.shape]
                    current_piece.rotate()
                    if not valid_space(current_piece, grid):
                        current_piece.shape = original_shape

        temp_grid = create_grid(locked_positions)
        for y, row in enumerate(current_piece.shape):
            for x, cell in enumerate(row):
                if cell and current_piece.y + y >= 0:
                    temp_grid[current_piece.y + y][current_piece.x + x] = current_piece.color

        draw_window(surface, temp_grid, score)

    pygame.quit()


if __name__ == "__main__":
    main()

