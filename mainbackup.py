
import pygame
import sys
from collections import deque
import heapq

pygame.init()

# Window settings
WIDTH = 900
HEIGHT = 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Lost Treasure Adventure")

# Colors
WHITE = (255, 255, 255)
BLACK = (30, 30, 40)
GREEN = (30, 180, 80)
GOLD = (255, 190, 40)
GRAY = (180, 180, 180)
BLUE = (40, 80, 150)

# Grid settings
CELL_SIZE = 60

maze = [
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [1, 1, 1, 1, 1, 0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

# Player starting position
player = [0, 0]

# Treasure position
treasure = [8, 9]

# BFS Algorithm
def bfs(maze, start, goal):

    queue = deque([[start]])
    visited = {tuple(start)}

    while queue:

        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path

        row, col = current

        # Possible movements
        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0])):

                if maze[new_row][new_col] == 0:

                    new_position = (new_row, new_col)

                    if new_position not in visited:

                        visited.add(new_position)

                        new_path = path + [new_position]

                        queue.append(new_path)

    return []
# DFS Algorithm
def dfs(maze, start, goal):

    stack = [[start]]
    visited = {tuple(start)}

    while stack:

        path = stack.pop()
        current = path[-1]

        if current == goal:
            return path

        row, col = current

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0])):

                if maze[new_row][new_col] == 0:

                    new_position = (new_row, new_col)

                    if new_position not in visited:

                        visited.add(new_position)

                        new_path = path + [new_position]

                        stack.append(new_path)

    return []
# UCS Algorithm
def ucs(maze, start, goal):

    priority_queue = [(0, [start])]
    visited = set()

    while priority_queue:

        cost, path = heapq.heappop(priority_queue)
        current = path[-1]

        if current == goal:
            return path

        if current in visited:
            continue

        visited.add(current)

        row, col = current

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0])):

                if maze[new_row][new_col] == 0:

                    new_position = (new_row, new_col)

                    if new_position not in visited:

                        new_cost = cost + 1
                        new_path = path + [new_position]

                        heapq.heappush(
                            priority_queue,
                            (new_cost, new_path)
                        )

    return []
# Heuristic Function
def heuristic(position, goal):

    return abs(position[0] - goal[0]) + abs(position[1] - goal[1])


# Greedy Best First Search
def greedy_search(maze, start, goal):

    priority_queue = [(heuristic(start, goal), [start])]
    visited = set()

    while priority_queue:

        h_cost, path = heapq.heappop(priority_queue)
        current = path[-1]

        if current == goal:
            return path

        if current in visited:
            continue

        visited.add(current)

        row, col = current

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0])):

                if maze[new_row][new_col] == 0:

                    new_position = (new_row, new_col)

                    if new_position not in visited:

                        new_path = path + [new_position]

                        new_h = heuristic(new_position, goal)

                        heapq.heappush(
                            priority_queue,
                            (new_h, new_path)
                        )

    return []
# Find path using BFS
bfs_path = bfs(maze, tuple(player), tuple(treasure))
# Find path using DFS
dfs_path = dfs(maze, tuple(player), tuple(treasure))
# Find path using UCS
ucs_path = ucs(maze, tuple(player), tuple(treasure))
# Find path using Heuristic Search
greedy_path = greedy_search(maze, tuple(player), tuple(treasure))

won = False
font = pygame.font.Font(None, 35)


running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Player movement
        if event.type == pygame.KEYDOWN:

            row, col = player

            if event.key == pygame.K_UP:
                row -= 1

            elif event.key == pygame.K_DOWN:
                row += 1

            elif event.key == pygame.K_LEFT:
                col -= 1

            elif event.key == pygame.K_RIGHT:
                col += 1

            # Check valid movement
            if (0 <= row < len(maze) and
                0 <= col < len(maze[0])):

                if maze[row][col] == 0:
                    player = [row, col]
                    if player == treasure:
                        won = True
    
    # Background
    screen.fill(BLACK)

    # Draw maze
    for row in range(len(maze)):
        for col in range(len(maze[0])):

            x = col * CELL_SIZE
            y = row * CELL_SIZE + 70

            if maze[row][col] == 1:
                color = BLUE
            else:
                color = WHITE

            pygame.draw.rect(
                screen, color,
                (x, y, CELL_SIZE, CELL_SIZE)
            )

            pygame.draw.rect(
                screen, GRAY,
                (x, y, CELL_SIZE, CELL_SIZE), 2
            )

    # Draw BFS path
    for position in bfs_path:
        row, col = position

        pygame.draw.rect(
            screen,
            (255, 80, 80),
            (
                col * CELL_SIZE + 15,
                row * CELL_SIZE + 85,
                30,
                30
            )
        )
            # Draw DFS path
    for position in dfs_path:
        row, col = position

        pygame.draw.rect(
            screen,
            (160, 50, 200),
            (
                col * CELL_SIZE + 20,
                row * CELL_SIZE + 20 + 70,
                20,
                20
            )
        )
            # Draw UCS path
    for position in ucs_path:
        row, col = position

        pygame.draw.rect(
            screen,
            (255, 140, 0),
            (
                col * CELL_SIZE + 25,
                row * CELL_SIZE + 25 + 70,
                10,
                10
            )
        )
            # Draw Heuristic Search path
    for position in greedy_path:
        row, col = position

        pygame.draw.rect(
            screen,
            (0, 200, 200),
            (
                col * CELL_SIZE + 20,
                row * CELL_SIZE + 20 + 70,
                20,
                20
            )
        )

    # Draw player
    pygame.draw.circle(
        screen, GREEN,
        (player[1] * CELL_SIZE + 30,
         player[0] * CELL_SIZE + 100),
        20
    )

    # Draw treasure
    pygame.draw.rect(
        screen, GOLD,
        (treasure[1] * CELL_SIZE + 10,
         treasure[0] * CELL_SIZE + 80,
         40, 40)
    )

    # Heading
    heading = font.render(
        "FIND THE HIDDEN TREASURE!",
        True, GOLD
    )
    screen.blit(heading, (250, 20))

    # BFS heading
    bfs_text = font.render(
        "BFS SHORTEST PATH",
        True, GOLD
    )
    screen.blit(bfs_text, (300, 620))

    # Winning message
    if won:
        win_font = pygame.font.Font(None, 55)
        message = win_font.render(
            "YOU FOUND THE TREASURE!",
            True, GOLD
        )
        screen.blit(message, (180, 570))

    pygame.display.update()