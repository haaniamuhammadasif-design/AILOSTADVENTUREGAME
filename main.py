
import pygame
import sys
import heapq
from collections import deque
import time

pygame.init()

# WINDOW SETTINGS
WIDTH = 900
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Lost Treasure Adventure")

# COLORS
WHITE = (255, 255, 255)
BLACK = (25, 20, 35)
GOLD = (255, 190, 40)
GREEN = (30, 180, 80)
BLUE = (40, 80, 150)
GRAY = (180, 180, 180)
RED = (255, 80, 80)
PURPLE = (160, 50, 200)
ORANGE = (255, 140, 0)
CYAN = (0, 200, 200)

# FONTS
title_font = pygame.font.Font(None, 75)
button_font = pygame.font.Font(None, 40)
font = pygame.font.Font(None, 32)
small_font = pygame.font.Font(None, 26)

def get_level_maze(level):

    if level == 1:
        return [
            [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 0, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
            [1, 1, 1, 1, 1, 0, 1, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
            [0, 1, 1, 1, 1, 0, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]

    elif level == 2:
        return [
            [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
            [1, 1, 0, 1, 0, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
            [0, 1, 1, 1, 1, 1, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 1, 1, 0, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]

    else:
        return [
            [0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
            [0, 1, 1, 0, 1, 0, 1, 0, 1, 0],
            [0, 0, 0, 0, 1, 0, 0, 0, 1, 0],
            [1, 1, 1, 0, 1, 1, 1, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]
current_level = 1
max_level = 3
# MAZE SETTINGS
CELL_SIZE = 60

maze = get_level_maze(current_level)
start = (0, 0)
treasure = (8, 9)

# AI ALGORITHMS


def bfs(maze, start, goal):
    queue = deque([[start]])
    visited = {start}
    nodes_explored = 0

    while queue:
        path = queue.popleft()
        current = path[-1]

        nodes_explored += 1

        if current == goal:
            return path, nodes_explored

        row, col = current

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            nr, nc = row + dr, col + dc

            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]):
                if maze[nr][nc] == 0:
                    new_pos = (nr, nc)

                    if new_pos not in visited:
                        visited.add(new_pos)
                        queue.append(path + [new_pos])

    return [], nodes_explored



def dfs(maze, start, goal):
    stack = [[start]]
    visited = {start}
    nodes_explored = 0

    while stack:
        path = stack.pop()
        current = path[-1]

        nodes_explored += 1

        if current == goal:
            return path, nodes_explored

        row, col = current
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            nr, nc = row + dr, col + dc

            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]):
                if maze[nr][nc] == 0:
                    new_pos = (nr, nc)

                    if new_pos not in visited:
                        visited.add(new_pos)
                        stack.append(path + [new_pos])

    return [], nodes_explored



def ucs(maze, start, goal):
    queue = [(0, [start])]
    visited = set()
    nodes_explored = 0

    while queue:
        cost, path = heapq.heappop(queue)
        current = path[-1]

        if current == goal:
            nodes_explored += 1
            return path, nodes_explored

        if current in visited:
            continue

        visited.add(current)
        nodes_explored += 1

        row, col = current

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            nr, nc = row + dr, col + dc

            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]):
                if maze[nr][nc] == 0:
                    new_pos = (nr, nc)

                    if new_pos not in visited:
                        heapq.heappush(
                            queue,
                            (cost + 1, path + [new_pos])
                        )

    return [], nodes_explored


def heuristic(position, goal):
    return abs(position[0] - goal[0]) + abs(position[1] - goal[1])



def greedy_search(maze, start, goal):
    queue = [(heuristic(start, goal), [start])]
    visited = set()
    nodes_explored = 0

    while queue:
        h_cost, path = heapq.heappop(queue)
        current = path[-1]

        if current == goal:
            nodes_explored += 1
            return path, nodes_explored

        if current in visited:
            continue

        visited.add(current)
        nodes_explored += 1

        row, col = current

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            nr, nc = row + dr, col + dc

            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]):
                if maze[nr][nc] == 0:
                    new_pos = (nr, nc)

                    if new_pos not in visited:
                        heapq.heappush(
                            queue,
                            (heuristic(new_pos, goal), path + [new_pos])
                        )

    return [], nodes_explored


# A STAR SEARCH

def astar(maze, start, goal):
    queue = [(heuristic(start, goal), 0, [start])]
    visited = {}
    nodes_explored = 0

    while queue:
        f_cost, g_cost, path = heapq.heappop(queue)
        current = path[-1]

        if current == goal:
            nodes_explored += 1
            return path, nodes_explored

        if current in visited and visited[current] <= g_cost:
            continue

        visited[current] = g_cost
        nodes_explored += 1

        row, col = current

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            nr, nc = row + dr, col + dc

            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]):
                if maze[nr][nc] == 0:
                    new_pos = (nr, nc)
                    new_g = g_cost + 1
                    new_f = new_g + heuristic(new_pos, goal)

                    if new_pos not in visited or new_g < visited[new_pos]:
                        heapq.heappush(
                            queue,
                            (new_f, new_g, path + [new_pos])
                        )

    return [], nodes_explored



# GAME VARIABLES
level_complete = False
player = [0, 0]
won = False

selected_algorithm = "BFS"
# KEY AND DOOR
key_position = (4, 5)
key_collected = False
door_position = (6, 5)
door_unlocked = False

# KNOWLEDGE BASE CLUES
game_clues = {
    "key": "A golden key can open the locked door.",
    "door": "Collect the key to unlock the door.",
    "treasure": "The treasure is waiting at the final destination.",
    "goal": "Congratulations! You discovered the treasure!"
}

# HEALTH AND LIVES
lives = 3
game_over = False
enemies = [(2, 4), (4, 8), (6, 2)]
# ENEMY MOVEMENT
enemy_directions = [
    (0, 1),
    (0, -1),
    (0, 1)
]

enemy_move_counter = 0
enemy_move_delay = 100
# COIN COLLECTION
coins = [
    (0, 3),
    (2, 2),
    (2, 6),
    (4, 3),
    (6, 4),
    (8, 5)
]

score = 0
bfs_path = []
dfs_path = []
ucs_path = []
greedy_path = []
astar_path = []
# AI PERFORMANCE STATISTICS
algorithm_stats = {
    "BFS": {"nodes": 0, "cost": 0, "time": 0},
    "DFS": {"nodes": 0, "cost": 0, "time": 0},
    "UCS": {"nodes": 0, "cost": 0, "time": 0},
    "Greedy": {"nodes": 0, "cost": 0, "time": 0},
    "A*": {"nodes": 0, "cost": 0, "time": 0}
}

def reset_game():
    global player, won, score, coins, key_collected, door_unlocked
    global bfs_path, dfs_path, ucs_path, greedy_path, astar_path
    global lives
    global game_over
    global enemies
    global enemy_directions, enemy_move_counter
    global maze, current_level, level_complete
    global algorithm_stats

    enemy_directions = [
    (0, 1),
    (0, -1),
    (0, 1)
]

    enemy_move_counter = 0
    maze = get_level_maze(current_level)
    player = [0, 0]
    enemies = [(2, 4), (4, 8), (6, 2)]
    lives = 3
    game_over = False
    won = False
    level_complete = False
    key_collected = False
    door_unlocked = False
    if current_level == 2:
      coins = [
        (0, 2),
        (2, 2),
        (2, 6),
        (4, 3),
        (6, 4),
        (8, 5)
    ]
    else:
      coins = [
        (0, 3),
        (2, 2),
        (2, 6),
        (4, 3),
        (6, 4),
        (8, 5)
    ]

    score = 0

    
    # BFS PERFORMANCE

    start_time = time.perf_counter()

    bfs_path, bfs_nodes = bfs(maze, start, treasure)

    end_time = time.perf_counter()

    algorithm_stats["BFS"] = {
        "nodes": bfs_nodes,
        "cost": len(bfs_path) - 1 if bfs_path else 0,
        "time": (end_time - start_time) * 1000
    }

    # OTHER AI ALGORITHMS

        # DFS PERFORMANCE

    start_time = time.perf_counter()

    dfs_path, dfs_nodes = dfs(maze, start, treasure)

    end_time = time.perf_counter()

    algorithm_stats["DFS"] = {
        "nodes": dfs_nodes,
        "cost": len(dfs_path) - 1 if dfs_path else 0,
        "time": (end_time - start_time) * 1000
    }
        # UCS PERFORMANCE

    start_time = time.perf_counter()

    ucs_path, ucs_nodes = ucs(maze, start, treasure)

    end_time = time.perf_counter()

    algorithm_stats["UCS"] = {
        "nodes": ucs_nodes,
        "cost": len(ucs_path) - 1 if ucs_path else 0,
        "time": (end_time - start_time) * 1000
    }
        # GREEDY PERFORMANCE

    start_time = time.perf_counter()

    greedy_path, greedy_nodes = greedy_search(maze, start, treasure)

    end_time = time.perf_counter()

    algorithm_stats["Greedy"] = {
        "nodes": greedy_nodes,
        "cost": len(greedy_path) - 1 if greedy_path else 0,
        "time": (end_time - start_time) * 1000
    }
        # A* PERFORMANCE

    start_time = time.perf_counter()

    astar_path, astar_nodes = astar(maze, start, treasure)

    end_time = time.perf_counter()

    algorithm_stats["A*"] = {
        "nodes": astar_nodes,
        "cost": len(astar_path) - 1 if astar_path else 0,
        "time": (end_time - start_time) * 1000
    }

    


# KNOWLEDGE BASE
def get_knowledge_base():

    knowledge = {
        "Player Location": tuple(player),
        "Key Location": key_position,
        "Key Collected": key_collected,
        "Door Location": door_position,
        "Door Unlocked": door_unlocked,
        "Treasure Location": treasure,
        "Remaining Coins": len(coins),
        "Remaining Enemies": len(enemies),
        "Current Level": current_level,
        "Clues": game_clues
    }

    return knowledge


# INFERENCE ENGINE

def apply_inference_rules():

    global door_unlocked

    knowledge = get_knowledge_base()

    # RULE 1: Key is required
    
    if not knowledge["Key Collected"]:
        return knowledge["Clues"]["key"]

    elif knowledge["Key Collected"] and not knowledge["Door Unlocked"]:
        return "You have the key! Find the locked door."

    elif knowledge["Player Location"] != knowledge["Treasure Location"]:
        return knowledge["Clues"]["treasure"]

    else:
        return knowledge["Clues"]["goal"]


# BUTTON FUNCTION
def draw_button(text, y, mouse_pos):
    rect = pygame.Rect(300, y, 300, 55)

    color = (130, 85, 35) if rect.collidepoint(mouse_pos) else (65, 45, 35)

    pygame.draw.rect(screen, color, rect, border_radius=10)
    pygame.draw.rect(screen, GOLD, rect, 2, border_radius=10)

    label = button_font.render(text, True, WHITE)
    screen.blit(label, (rect.centerx - label.get_width() // 2,
                        rect.centery - label.get_height() // 2))

    return rect


# INSTRUCTIONS SCREEN
def show_instructions():
    instruction_running = True

    while instruction_running:
        screen.fill(BLACK)

        heading = title_font.render("HOW TO PLAY", True, GOLD)
        screen.blit(heading, (270, 70))

        instructions = [
            "Use arrow keys to move your explorer.",
            "Avoid the blue walls.",
            "Explore the maze to find the treasure.",
            "AI algorithms calculate paths to the goal.",
            "Press ESC to return to the main menu."
        ]

        for i, line in enumerate(instructions):
            text = small_font.render(line, True, WHITE)
            screen.blit(text, (130, 210 + i * 55))

        back = button_font.render("Press ESC to go back", True, GOLD)
        screen.blit(back, (270, 530))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    instruction_running = False

        pygame.display.update()


# AI ALGORITHMS SCREEN
def show_algorithms():
    algorithm_running = True

    while algorithm_running:
        screen.fill(BLACK)

        heading = title_font.render("AI ALGORITHMS", True, GOLD)
        screen.blit(heading, (260, 60))

        lines = [
            "BFS - Breadth First Search (Red)",
            "DFS - Depth First Search (Purple)",
            "UCS - Uniform Cost Search (Orange)",
            "Greedy - Heuristic Search (Cyan)",
            "A* - A Star Search (Yellow)",
            "Press ESC to return"
        ]

        for i, line in enumerate(lines):
            text = font.render(line, True, WHITE)
            screen.blit(text, (170, 180 + i * 55))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    algorithm_running = False

        pygame.display.update()

# BONUS LEVEL
def play_bonus_level():

    global score

    bonus_maze = [
        [0, 0, 0, 1, 0, 0, 0, 0, 1, 0],
        [1, 1, 0, 1, 0, 1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
        [0, 1, 1, 1, 0, 1, 0, 1, 1, 0],
        [0, 0, 0, 1, 0, 0, 0, 1, 0, 0],
        [1, 1, 0, 1, 1, 1, 0, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]

    bonus_player = [0, 0]
    bonus_exit = (6, 9)

    bonus_coins = [
        (0, 1),
        (2, 3),
        (4, 5),
        (6, 8)
    ]

    bonus_running = True
    portal_time = 0
    bonus_clock = pygame.time.Clock()

    while bonus_running:

        screen.fill(BLACK)

        portal_time += 1
        portal_glow = 25 + (portal_time % 10)

        heading = title_font.render(
            "BONUS LEVEL", True, GOLD
        )
        screen.blit(heading, (300, 15))

        instruction = small_font.render(
            "Collect coins and reach the Magic Portal!",
            True, WHITE
        )
        screen.blit(instruction, (230, 65))

        # DRAW BONUS MAZE
        for row in range(len(bonus_maze)):
            for col in range(len(bonus_maze[0])):

                x = col * CELL_SIZE
                y = row * CELL_SIZE + 110

                if bonus_maze[row][col] == 1:
                    color = (115, 90, 135)
                else:
                    color = (75, 65, 95)

                pygame.draw.rect(
                    screen, color,
                    (x, y, CELL_SIZE, CELL_SIZE)
                )

                pygame.draw.rect(
                    screen, (50, 40, 60),
                    (x, y, CELL_SIZE, CELL_SIZE), 2
                )

                # BRICK PATTERN
                if bonus_maze[row][col] == 1:

                    brick_color = (175, 145, 195)

                    pygame.draw.line(
                        screen, brick_color,
                        (x + 3, y + 20),
                        (x + 57, y + 20), 2
                    )

                    pygame.draw.line(
                        screen, brick_color,
                        (x + 3, y + 40),
                        (x + 57, y + 40), 2
                    )

                    if row % 2 == 0:
                        pygame.draw.line(
                            screen, brick_color,
                            (x + 30, y + 2),
                            (x + 30, y + 20), 2
                        )
                        pygame.draw.line(
                            screen, brick_color,
                            (x + 15, y + 20),
                            (x + 15, y + 40), 2
                        )
                        pygame.draw.line(
                            screen, brick_color,
                            (x + 30, y + 40),
                            (x + 30, y + 58), 2
                        )
                    else:
                        pygame.draw.line(
                            screen, brick_color,
                            (x + 15, y + 2),
                            (x + 15, y + 20), 2
                        )
                        pygame.draw.line(
                            screen, brick_color,
                            (x + 30, y + 20),
                            (x + 30, y + 40), 2
                        )
                        pygame.draw.line(
                            screen, brick_color,
                            (x + 15, y + 40),
                            (x + 15, y + 58), 2
                        )

        # DRAW BONUS COINS
        for coin in bonus_coins:

            cx = coin[1] * CELL_SIZE + 30
            cy = coin[0] * CELL_SIZE + 140

            pygame.draw.circle(
                screen, GOLD, (cx, cy), 12
            )
            pygame.draw.circle(
                screen, WHITE, (cx - 3, cy - 3), 4
            )

        # DRAW MAGIC PORTAL
        exit_x = bonus_exit[1] * CELL_SIZE
        exit_y = bonus_exit[0] * CELL_SIZE + 110

        pygame.draw.circle(
            screen, (70, 20, 130),
            (exit_x + 30, exit_y + 30), portal_glow
        )

        pygame.draw.circle(
            screen, (180, 80, 255),
            (exit_x + 30, exit_y + 30), portal_glow - 5
        )

        pygame.draw.circle(
            screen, (35, 10, 65),
            (exit_x + 30, exit_y + 30), 18
        )

        pygame.draw.ellipse(
            screen, (130, 50, 220),
            (exit_x + 22, exit_y + 12, 16, 36)
        )

        # DRAW PIXEL ART EXPLORER
        px = bonus_player[1] * CELL_SIZE
        py = bonus_player[0] * CELL_SIZE + 110

        pygame.draw.rect(
            screen, BLACK, (px + 12, py + 50, 36, 5)
        )

        # Boots
        pygame.draw.rect(
            screen, (75, 40, 20), (px + 15, py + 41, 13, 8)
        )
        pygame.draw.rect(
            screen, (75, 40, 20), (px + 33, py + 41, 13, 8)
        )

        # Body
        pygame.draw.rect(
            screen, (130, 75, 30), (px + 17, py + 25, 26, 17)
        )

        # Backpack
        pygame.draw.rect(
            screen, (90, 45, 20), (px + 9, py + 27, 9, 15)
        )

        # Face
        pygame.draw.rect(
            screen, (235, 170, 110), (px + 19, py + 11, 22, 17)
        )

        # Hair
        pygame.draw.rect(
            screen, (65, 35, 15), (px + 17, py + 7, 27, 8)
        )
        pygame.draw.rect(
            screen, (65, 35, 15), (px + 14, py + 13, 7, 5)
        )

        # Eyes
        pygame.draw.rect(
            screen, BLACK, (px + 25, py + 17, 3, 3)
        )
        pygame.draw.rect(
            screen, BLACK, (px + 34, py + 17, 3, 3)
        )

        # Hat
        pygame.draw.rect(
            screen, (110, 65, 25), (px + 14, py + 5, 32, 5)
        )
        pygame.draw.rect(
            screen, (145, 90, 35), (px + 19, py + 1, 23, 7)
        )

        # Torch
        pygame.draw.rect(
            screen, (100, 55, 20), (px + 46, py + 20, 5, 18)
        )
        pygame.draw.rect(
            screen, (255, 120, 0), (px + 45, py + 12, 8, 9)
        )
        pygame.draw.rect(
            screen, GOLD, (px + 47, py + 9, 4, 6)
        )

        # REMAINING COINS
        coins_text = font.render(
            "Coins Left: " + str(len(bonus_coins)),
            True, WHITE
        )
        screen.blit(coins_text, (30, 600))

                # BONUS INFORMATION PANEL
        panel_rect = pygame.Rect(625, 190, 255, 350)

        pygame.draw.rect(
            screen, (55, 45, 75), panel_rect,
            border_radius=12
        )

        pygame.draw.rect(
            screen, (180, 110, 230), panel_rect,
            3, border_radius=12
        )

        panel_title = font.render(
            "BONUS MISSION", True, GOLD
        )
        screen.blit(panel_title, (645, 215))

        pygame.draw.line(
            screen, GOLD, (645, 260), (855, 260), 2
        )

        info_lines = [
            "MISSION",
            "Collect all coins",
            "Find the Magic Portal",
            " ",
            "CONTROLS",
            "UP - Move Up",
            "DOWN - Move Down",
            "LEFT - Move Left",
            "RIGHT - Move Right",
            "ESC - Exit"
        ]

        for i, line in enumerate(info_lines):
            color = GOLD if line in ["MISSION", "CONTROLS"] else WHITE

            info_text = small_font.render(
                line, True, color
            )
            screen.blit(info_text, (645, 280 + i * 24))
        # SCORE
        score_text = font.render(
            "Score: " + str(score), True, GOLD
        )
        screen.blit(score_text, (740, 600))

        # EVENTS
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                row, col = bonus_player

                if event.key == pygame.K_UP:
                    row -= 1
                elif event.key == pygame.K_DOWN:
                    row += 1
                elif event.key == pygame.K_LEFT:
                    col -= 1
                elif event.key == pygame.K_RIGHT:
                    col += 1
                elif event.key == pygame.K_ESCAPE:
                    bonus_running = False
                    continue
                else:
                    continue

                if (
                    0 <= row < len(bonus_maze)
                    and 0 <= col < len(bonus_maze[0])
                ):
                    if bonus_maze[row][col] == 0:

                        bonus_player = [row, col]

                        if tuple(bonus_player) in bonus_coins:
                            bonus_coins.remove(tuple(bonus_player))
                            score += 20

                        if tuple(bonus_player) == bonus_exit:
                            score += 100
                            bonus_running = False

        pygame.display.update()
        bonus_clock.tick(30)
# GAME SCREEN
def play_game():
    global player, won, score, coins, key_collected, door_unlocked
    global lives, game_over, selected_algorithm
    global enemies, enemy_directions
    global enemy_move_counter
    global current_level
    global level_complete
    bonus_message_time = 0
    bonus_level_completed = False

    screen.fill(BLACK)
    pygame.display.flip()

    reset_game()
    game_running = True

    while game_running:
                # MOVE ENEMIES
        enemy_move_counter += 1

        if enemy_move_counter >= enemy_move_delay:
            enemy_move_counter = 0

            for i in range(len(enemies)):
                row, col = enemies[i]
                dr, dc = enemy_directions[i]

                new_row = row + dr
                new_col = col + dc

                if (0 <= new_row < len(maze) and
                    0 <= new_col < len(maze[0]) and
                    maze[new_row][new_col] == 0):

                    enemies[i] = (new_row, new_col)
                else:
                    enemy_directions[i] = (-dr, -dc)
                            # CHECK ENEMY COLLISION
        if tuple(player) in enemies:
            enemies.remove(tuple(player))
            lives -= 1

            if lives <= 0:
                game_over = True
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        game_running = False
                continue
            if level_complete:
                if event.type == pygame.KEYDOWN:
                   if event.key == pygame.K_SPACE:

                      if current_level < max_level:
                          current_level += 1
                          screen.fill(BLACK)
                          pygame.display.flip()

                          reset_game()
                          bonus_level_completed = False

                      else:
                          won = True
                          level_complete = False
                          game_running = False
                continue

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_1:
                    selected_algorithm = "BFS"
                elif event.key == pygame.K_2:
                    selected_algorithm = "DFS"
                elif event.key == pygame.K_3:
                    selected_algorithm = "UCS"
                elif event.key == pygame.K_4:
                    selected_algorithm = "Greedy"
                elif event.key == pygame.K_5:
                    selected_algorithm = "A*"

                elif event.key == pygame.K_ESCAPE:
                    game_running = False

                row, col = player

                if event.key == pygame.K_UP:
                    row -= 1
                elif event.key == pygame.K_DOWN:
                    row += 1
                elif event.key == pygame.K_LEFT:
                    col -= 1
                elif event.key == pygame.K_RIGHT:
                    col += 1

                if 0 <= row < len(maze) and 0 <= col < len(maze[0]):
                    if maze[row][col] == 0:

                        if (row, col) == door_position and not key_collected:
                            continue

                        if (row, col) == door_position and key_collected and not door_unlocked:
                           door_unlocked = True
                           score += 50
                           bonus_message_time = pygame.time.get_ticks()   

                        player = [row, col]
                        if tuple(player) == door_position and door_unlocked and not bonus_level_completed:
                           bonus_level_completed = True
                           screen.fill(BLACK)
                           pygame.display.flip()

                           play_bonus_level()

                           screen.fill(BLACK)
                           pygame.display.flip()
                           continue

                        if tuple(player) in coins:
                            coins.remove(tuple(player))
                            score += 10

                        if tuple(player) == key_position:
                            key_collected = True

                        if tuple(player) in enemies:
                            enemies.remove(tuple(player))
                            lives -= 1

                            if lives <= 0:
                               game_over = True

                        if tuple(player) == treasure:
                            level_complete = True

            

        if game_over:
            screen.fill((15, 10, 25))

            heading = title_font.render("GAME OVER!", True, RED)
            screen.blit(heading, (300, 180))

            score_message = font.render(
                "Your Final Score: " + str(score), True, GOLD
            )
            screen.blit(score_message, (330, 290))

            restart_message = button_font.render(
                "Press R to Play Again", True, WHITE
            )
            screen.blit(restart_message, (300, 390))

            menu_message = small_font.render(
                "Press ESC to Main Menu", True, WHITE
            )
            screen.blit(menu_message, (330, 460))

            pygame.display.update()
            continue
        if level_complete:
            

            # CENTER MESSAGE BOX
            box_rect = pygame.Rect(130, 230, 640, 210)

            pygame.draw.rect(
                screen, (25, 20, 40), box_rect, border_radius=15
            )
            pygame.draw.rect(
                screen, GOLD, box_rect, 3, border_radius=15
            )

            heading = title_font.render(
                "LEVEL " + str(current_level) + " COMPLETED!",
                True, GOLD
            )
            screen.blit(
                heading,
                (WIDTH // 2 - heading.get_width() // 2, 255)
            )

            message = font.render(
                "Congratulations! You found the treasure!",
                True, WHITE
            )
            screen.blit(
                message,
                (WIDTH // 2 - message.get_width() // 2, 325)
            )

            if current_level < max_level:
                next_text = button_font.render(
                    "Press SPACE for Level " + str(current_level + 1),
                    True, GREEN
                )
            else:
                next_text = button_font.render(
                    "Press SPACE to finish!",
                    True, GREEN
                )

            screen.blit(
                next_text,
                (WIDTH // 2 - next_text.get_width() // 2, 385)
            )

            pygame.display.update()
            continue
        

        # DRAW MAZE
        for row in range(len(maze)):
            for col in range(len(maze[0])):

                x = col * CELL_SIZE
                y = row * CELL_SIZE + 80

                color = (65, 65, 80) if maze[row][col] == 1 else (115, 95, 75)

                pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(screen, (45, 40, 38), (x, y, CELL_SIZE, CELL_SIZE), 2)
                
                # STONE WALL DETAILS
                if maze[row][col] == 1:
                    pygame.draw.line(
                    screen, (95, 95, 110),
                    (x + 5, y + 20), (x + 55, y + 20), 2
                     )

                    pygame.draw.line(
                    screen, (95, 95, 110),
                    (x + 5, y + 42), (x + 55, y + 42), 2
                     )

                    pygame.draw.line(
                    screen, (95, 95, 110),
                    (x + 30, y + 20), (x + 30, y + 42), 2
                     )
                    
        # DRAW AI PATHS
        if selected_algorithm == "BFS":
           paths = [(bfs_path, RED, 18)]

        elif selected_algorithm == "DFS":
           paths = [(dfs_path, PURPLE, 18)]

        elif selected_algorithm == "UCS":
           paths = [(ucs_path, ORANGE, 18)]

        elif selected_algorithm == "Greedy":
           paths = [(greedy_path, CYAN, 18)]

        elif selected_algorithm == "A*":
           paths = [(astar_path, GOLD, 18)]

        for path, color, size in paths:
            for position in path:
                row, col = position

                pygame.draw.rect(
                    screen, color,
                    (
                        col * CELL_SIZE + (60-size)//2,
                        row * CELL_SIZE + 80 + (60-size)//2,
                        size, size
                    )
                )
                        # DRAW LOCKED DOOR
                dx = door_position[1] * CELL_SIZE
                dy = door_position[0] * CELL_SIZE + 80

                if not door_unlocked:
                      pygame.draw.rect(screen, (100, 50, 20),
                             (dx + 8, dy + 5, 44, 50))
                      pygame.draw.rect(screen, GOLD,
                             (dx + 8, dy + 5, 44, 50), 3)
                      pygame.draw.circle(screen, GOLD, (dx + 40, dy + 30), 4)
                else:
                      pygame.draw.rect(screen, (40, 150, 70),
                             (dx + 8, dy + 5, 44, 50), 3)
                        
        # DRAW PIXEL ART EXPLORER
        px = player[1] * CELL_SIZE
        py = player[0] * CELL_SIZE + 80

# Shadow
        pygame.draw.rect(screen, BLACK, (px + 12, py + 50, 36, 5))

# Boots
        pygame.draw.rect(screen, (75, 40, 20), (px + 15, py + 41, 13, 8))
        pygame.draw.rect(screen, (75, 40, 20), (px + 33, py + 41, 13, 8))

# Body / Jacket
        pygame.draw.rect(screen, (130, 75, 30), (px + 17, py + 25, 26, 17))

# Backpack
        pygame.draw.rect(screen, (90, 45, 20), (px + 9, py + 27, 9, 15))

# Face
        pygame.draw.rect(screen, (235, 170, 110), (px + 19, py + 11, 22, 17))

# Hair
        pygame.draw.rect(screen, (65, 35, 15), (px + 17, py + 7, 27, 8))
        pygame.draw.rect(screen, (65, 35, 15), (px + 14, py + 13, 7, 5))

# Eyes
        pygame.draw.rect(screen, BLACK, (px + 25, py + 17, 3, 3))
        pygame.draw.rect(screen, BLACK, (px + 34, py + 17, 3, 3))

# Explorer Hat
        pygame.draw.rect(screen, (110, 65, 25), (px + 14, py + 5, 32, 5))
        pygame.draw.rect(screen, (145, 90, 35), (px + 19, py + 1, 23, 7))

# Torch
        pygame.draw.rect(screen, (100, 55, 20), (px + 46, py + 20, 5, 18))
        pygame.draw.rect(screen, (255, 120, 0), (px + 45, py + 12, 8, 9))
        pygame.draw.rect(screen, GOLD, (px + 47, py + 9, 4, 6))
                

        # DRAW PIXEL ART TREASURE CHEST
        tx = treasure[1] * CELL_SIZE
        ty = treasure[0] * CELL_SIZE + 80

# Chest shadow
        pygame.draw.rect(screen, BLACK, (tx + 10, ty + 48, 40, 5))

# Chest wooden body
        pygame.draw.rect(screen, (120, 65, 25), (tx + 10, ty + 27, 40, 23))

# Golden border
        pygame.draw.rect(screen, GOLD, (tx + 10, ty + 27, 40, 23), 3)

# Chest lid
        pygame.draw.rect(screen, (155, 85, 30), (tx + 8, ty + 18, 44, 12))
        pygame.draw.rect(screen, GOLD, (tx + 8, ty + 18, 44, 12), 3)

# Golden lock
        pygame.draw.rect(screen, GOLD, (tx + 26, ty + 31, 9, 12))
        pygame.draw.rect(screen, BLACK, (tx + 29, ty + 34, 3, 5))

# Sparkles
        pygame.draw.circle(screen, GOLD, (tx + 5, ty + 13), 3)
        pygame.draw.circle(screen, GOLD, (tx + 53, ty + 10), 3)

        

                # AI CONTROL PANEL
        pygame.draw.rect(
            screen, (35, 30, 45),
            (250, 5, 640, 65),
            border_radius=10
        )

        pygame.draw.rect(
            screen, GOLD,
            (280, 5, 600, 65),
            2,
            border_radius=10
        )
       

        # PANEL HEADING
        panel_title = font.render(
            "AI CONTROL CENTER",
            True, GOLD
        )
        screen.blit(panel_title, (295, 10))

        # SELECTED ALGORITHM
        algorithm_text = font.render(
            "Selected AI: " + selected_algorithm,
            True, WHITE
        )
        screen.blit(algorithm_text, (295, 40))

        # ALGORITHM DESCRIPTION
        descriptions = {
            "BFS": "Explores level by level",
            "DFS": "Explores one path deeply",
            "UCS": "Finds the lowest cost path",
            "Greedy": "Uses distance to the goal",
            "A*": "Combines cost and heuristic"
        }

        description_text = small_font.render(
            descriptions[selected_algorithm],
            True, WHITE
        )
        screen.blit(description_text, (570, 42))
        
        legend = small_font.render(
            "BFS: Red | DFS: Purple | UCS: Orange | Greedy: Cyan | A*: Gold",
            True, WHITE
        )
        screen.blit(legend, (35, 625))

        if won:
            message = font.render("YOU FOUND THE TREASURE!", True, GOLD)
            screen.blit(message, (300, 570))
            
                # DRAW GOLDEN KEY
        if not key_collected:
            key_x = key_position[1] * CELL_SIZE + 30
            key_y = key_position[0] * CELL_SIZE + 110

            pygame.draw.circle(screen, GOLD, (key_x, key_y), 10, 4)
            pygame.draw.rect(screen, GOLD, (key_x + 8, key_y - 3, 20, 6))
            pygame.draw.rect(screen, GOLD, (key_x + 22, key_y, 5, 7))
            # DRAW COINS ON TOP
        for coin in coins:
            coin_x = coin[1] * CELL_SIZE + 30
            coin_y = coin[0] * CELL_SIZE + 110

            pygame.draw.circle(screen, GOLD, (coin_x, coin_y), 12)
            pygame.draw.circle(screen, WHITE, (coin_x - 3, coin_y - 3), 4)
                    # DRAW PIXEL ART ENEMIES
        for enemy in enemies:
            ex = enemy[1] * CELL_SIZE
            ey = enemy[0] * CELL_SIZE + 80

            # Monster body
            pygame.draw.rect(screen, PURPLE, (ex + 12, ey + 20, 36, 28))

            # Monster head
            pygame.draw.rect(screen, (190, 60, 210), (ex + 10, ey + 12, 40, 25))

            # Eyes
            pygame.draw.rect(screen, WHITE, (ex + 18, ey + 20, 8, 8))
            pygame.draw.rect(screen, WHITE, (ex + 34, ey + 20, 8, 8))

            pygame.draw.rect(screen, BLACK, (ex + 21, ey + 23, 4, 4))
            pygame.draw.rect(screen, BLACK, (ex + 37, ey + 23, 4, 4))

            # Mouth
            pygame.draw.rect(screen, RED, (ex + 24, ey + 33, 12, 5))

            # Feet
            pygame.draw.rect(screen, PURPLE, (ex + 15, ey + 45, 10, 8))
            pygame.draw.rect(screen, PURPLE, (ex + 35, ey + 45, 10, 8))

        # DRAW LIVES
        pygame.draw.rect(screen, BLACK, (745, 615, 150, 35))

        lives_text = font.render("Lives: " + str(lives), True, WHITE)
        screen.blit(lives_text, (750, 620))

                # SCORE AND LEVEL PANEL
        
        pygame.draw.rect(
            screen, (35, 30, 45),
            (15, 5, 220, 65),
            border_radius=10
        )

        pygame.draw.rect(
            screen, GOLD,
            (15, 5, 220, 65),
            2,
            border_radius=10
        )

        score_text = font.render(
            "Score: " + str(score), True, GOLD
        )
        screen.blit(score_text, (30, 12))

        level_text = font.render(
            "LEVEL: " + str(current_level), True, WHITE
        )
        screen.blit(level_text, (30, 40))
        
        # AI KNOWLEDGE BASE PANEL

        knowledge = get_knowledge_base()

        panel_rect = pygame.Rect(620, 100, 270, 230)

        pygame.draw.rect(screen, (35, 30, 45), panel_rect)
        pygame.draw.rect(screen, GOLD, panel_rect, 2)

        kb_title = font.render("KNOWLEDGE BASE", True, GOLD)
        screen.blit(kb_title, (635, 115))

        kb_lines = [
            "Player: " + str(knowledge["Player Location"]),
            "Key: " + ("Collected" if knowledge["Key Collected"] else "Missing"),
            "Door: " + ("Unlocked" if knowledge["Door Unlocked"] else "Locked"),
            "Coins: " + str(knowledge["Remaining Coins"]),
            "Enemies: " + str(knowledge["Remaining Enemies"]),
            "Level: " + str(knowledge["Current Level"])
        ]

        for i, line in enumerate(kb_lines):
            kb_text = small_font.render(line, True, WHITE)
            screen.blit(kb_text, (635, 155 + i * 28))

        # AI DECISION PANEL

        decision_rect = pygame.Rect(620, 340, 270, 80)

        pygame.draw.rect(screen, (35, 30, 45), decision_rect)
        pygame.draw.rect(screen, GREEN, decision_rect, 2)

        advice = apply_inference_rules()

        if not knowledge["Key Collected"]:
            decision = "Find the golden key!"
            clue_text = knowledge["Clues"]["key"]

        elif not knowledge["Door Unlocked"]:
            decision = "Unlock the door!"
            clue_text = knowledge["Clues"]["door"]

        elif knowledge["Player Location"] != knowledge["Treasure Location"]:
            decision = "Move towards treasure!"
            clue_text = knowledge["Clues"]["treasure"]

        else:
            decision = "Treasure found!"
            clue_text = knowledge["Clues"]["goal"]

        advice_title = font.render("AI DECISION:", True, GREEN)
        screen.blit(advice_title, (635, 345))

        decision_text = small_font.render(decision, True, CYAN)
        screen.blit(decision_text, (635, 380))

        # AI CLUE PANEL

        clue_rect = pygame.Rect(620, 430, 270, 90)

        pygame.draw.rect(screen, (35, 30, 45), clue_rect)
        pygame.draw.rect(screen, GOLD, clue_rect, 2)

        clue_title = font.render("AI CLUE:", True, GOLD)
        screen.blit(clue_title, (635, 435))

        clue_words = clue_text.split()
        clue_line = ""
        clue_y = 470

        for word in clue_words:
            if len(clue_line + word) > 27:
                clue_surface = small_font.render(
                    clue_line, True, WHITE
                )
                screen.blit(clue_surface, (635, clue_y))
                clue_y += 20
                clue_line = ""

            clue_line += word + " "

        if clue_line:
            clue_surface = small_font.render(
                clue_line, True, WHITE
            )
            screen.blit(clue_surface, (635, clue_y))

        # AI PERFORMANCE PANEL

        stats_rect = pygame.Rect(620, 530, 270, 85)

        pygame.draw.rect(screen, (35, 30, 45), stats_rect)
        pygame.draw.rect(screen, CYAN, stats_rect, 2)

        stats_title = small_font.render(
            "AI PERFORMANCE: " + selected_algorithm,
            True, CYAN
        )
        screen.blit(stats_title, (630, 535))

        stats = algorithm_stats[selected_algorithm]

        nodes_text = small_font.render(
            "Nodes: " + str(stats["nodes"]),
            True, WHITE
        )
        screen.blit(nodes_text, (630, 560))

        cost_text = small_font.render(
            "Path Cost: " + str(stats["cost"]),
            True, WHITE
        )
        screen.blit(cost_text, (755, 560))

        time_text = small_font.render(
            "Time: " + format(stats["time"], ".3f") + " ms",
            True, GOLD
        )
        screen.blit(time_text, (630, 585))

                # BONUS REWARD POPUP
        if bonus_message_time > 0 and pygame.time.get_ticks() - bonus_message_time < 1500:
            bonus_box = pygame.Rect(180, 230, 540, 150)

            # Dark background
            pygame.draw.rect(
                screen, (20, 15, 35),
                bonus_box, border_radius=15
            )

            # Golden border
            pygame.draw.rect(
                screen, GOLD,
                bonus_box, 4, border_radius=15
            )

            # Heading
            bonus_title = title_font.render(
                "DOOR UNLOCKED!",
                True, GOLD
            )

            screen.blit(
                bonus_title,
                (WIDTH // 2 - bonus_title.get_width() // 2, 250)
            )

            # Reward
            bonus_points = font.render(
                "+50 BONUS POINTS!",
                True, GREEN
            )

            screen.blit(
                bonus_points,
                (WIDTH // 2 - bonus_points.get_width() // 2, 315)
            )

        pygame.display.update()
        if won:
            screen.fill(BLACK)

            heading = title_font.render("YOU WON!", True, GOLD)
            screen.blit(
                heading,
                (WIDTH // 2 - heading.get_width() // 2, 200)
        )

            message = font.render(
                "You completed all 3 levels!",
                True, WHITE
        )
            screen.blit(
               message,
               (WIDTH // 2 - message.get_width() // 2, 300)
        )

            pygame.display.flip()
            pygame.time.delay(3000)


# MAIN MENU
def main_menu():
    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()

        screen.fill(BLACK)

        pygame.draw.rect(
            screen, GOLD,
            (15, 15, WIDTH - 30, HEIGHT - 30), 3
        )

        title = title_font.render("LOST TREASURE", True, GOLD)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 75))

        subtitle = small_font.render(
            "AN INTELLIGENT ADVENTURE",
            True, WHITE
        )
        screen.blit(subtitle, (315, 155))

        buttons = [
            ("START GAME", 230),
            ("INSTRUCTIONS", 310),
            ("AI ALGORITHMS", 390),
            ("EXIT GAME", 470)
        ]

        for text, y in buttons:
            draw_button(text, y, mouse_pos)

        footer = small_font.render(
            "EXPLORE  |  SEARCH  |  DISCOVER",
            True, GOLD
        )
        screen.blit(footer, (310, 560))

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                 pygame.quit()
                 sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                for text, y in buttons:
                    rect = pygame.Rect(300, y, 300, 55)

                    if rect.collidepoint(event.pos):

                        if text == "START GAME":
                            play_game()
                            screen.fill(BLACK)
                            pygame.display.flip()

                        elif text == "INSTRUCTIONS":
                            show_instructions()

                        elif text == "AI ALGORITHMS":
                            show_algorithms()

                        elif text == "EXIT GAME":
                            running = False

        pygame.display.update()


# START PROGRAM
main_menu()

pygame.quit()
sys.exit()

