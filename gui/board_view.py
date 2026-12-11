import tkinter as tk
import math
from core.game import BOARD_SIZE, CELL_COUNT, DOME, EMPTY ,State

TILE_WIDTH = 150
TILE_HEIGHT = 75
ORIGIN_X = 500
ORIGIN_Y = 150

#ben7wel el row,column numbers le pixel coordinates, ex:(1,0) -> (425,187)
def cell_to_screen(row,column): 
    x = ORIGIN_X + (column - row) * TILE_WIDTH // 2 #benedrab fe nos el width msh el width kollo 3shan el board marsoma bshkl diagonally, therefore kol harka ben el cell w el tanya bt3ml shift by half only
    y = ORIGIN_Y + (column + row) * TILE_HEIGHT//2  #nafs el concept
    return x,y

#calculate el four corners bta3t el tile
def tile_corners(row, column):
    x,y = cell_to_screen(row,column) #retrieve el pixel coordinates elli 3mlnahom
    half_width = TILE_WIDTH // 2 
    half_height = TILE_HEIGHT // 2
    return [ #return el 4 coordinates (wa7da for each vertex - zaker geomtry !) 
        x, y, #top coordinate (x,y)
        x + half_width, y + half_height, #right coordiante 
        x, y + TILE_HEIGHT, #bottom coordinate
        x - half_width, y + half_height, # left 
    ]
#3ks el cell_to_screen, bast5dmha fe el human placements, lama ydos 3la cordinate fa tet7wl le (row,column)
def screen_to_cell(x,y):
    u = (x - ORIGIN_X) / (TILE_WIDTH / 2)
    v = (y - ORIGIN_Y - TILE_HEIGHT / 2) / (TILE_HEIGHT / 2)
    column = math.floor((u + v) / 2 + 0.5)
    row = math.floor((v - u) / 2 + 0.5)
    if 0 <= row < BOARD_SIZE and 0 <= column < BOARD_SIZE:
        return row * BOARD_SIZE + column
    return None


LEVEL_HEIGHT = 20
LEVEL_SCALE = {1: 1.0, 2: 0.75, 3: 0.5}
TOP_COLORS = {1: "#8FA893",2: "#9BB8CD",3: "#D5DFE2"}
LEFT_COLORS = {1: "#708A76",2: "#7899AD",3: "#AEBFC3"}
RIGHT_COLORS = {1: "#617968",2: "#68869A",3: "#96A9AE"}
OUTLINE = "#2B3A30"

#7ark el block upwards - check law el index elli ana wa2ef 3leeha de Y coordinate, law Y -> na2s el mn el index LEVEL_HEIGHT, lma t3ml subtract el block betl3 le fo2
def lift(corners, amount):
    return [value - amount if index % 2 == 1 else value for index, value in enumerate(corners)]

def scale_corners(corners, factor):
    center_x = corners[0]
    center_y = corners[1] + TILE_HEIGHT / 2
    result = []
    for index, value in enumerate(corners):
        center = center_x if index % 2 == 0 else center_y
        result.append(center + (value - center) * factor)
    return result

def stack_height(level):
    total = 0
    for n in range(1, level + 1):
        total += LEVEL_HEIGHT * LEVEL_SCALE[n]
    return total

# b3ml 3d visualization lel block
def draw_block(canvas, row, column, level):
    ground = scale_corners(tile_corners(row, column), LEVEL_SCALE[level])
    base = lift(ground, stack_height(level - 1))
    top = lift(ground, stack_height(level))
    left_face = top[6:8] + top[4:6] + base[4:6] + base[6:8]
    right_face = top[2:4] + top[4:6] + base[4:6] + base[2:4]
    canvas.create_polygon(left_face, fill=LEFT_COLORS[level], outline=OUTLINE)
    canvas.create_polygon(right_face, fill=RIGHT_COLORS[level], outline=OUTLINE)
    canvas.create_polygon(top, fill=TOP_COLORS[level], outline=OUTLINE)

def draw_dome(canvas, row, column):
    x, y = cell_to_screen(row, column) #bageeb el coordinates
    center_y = y + TILE_HEIGHT // 2 - stack_height(3) - 6 # bageeb el tower height 3shan el dome lazem tb2a fo2
    #shadow (ta7t el dome w mta7arak yemeen w ta7t shwaya 3aks el light)
    canvas.create_oval(
        x - 20, center_y - 8, 
        x + 25, center_y + 17, 
        fill="#8c929c", outline=""  # ghama2 el color da law el tower roof gham2
    )
    # draw el oval (dome), bta5od 4 coordinates, left, top, right, bottom
    canvas.create_oval(
        x - 22, center_y - 14, 
        x + 22, center_y + 14, 
        fill="#0e2446", outline="#1b3f7a"
    )

    # layers 3shan tedi e7sas 3D
    layers = [
        (0.85, "#143261"),
        (0.68, "#1b4382"),
        (0.50, "#2456a6"),
        (0.30, "#3b74cf"),
        (0.14, "#6ea0f0")  # el lam3a
    ]

    for i, (scale, color) in enumerate(layers):
        rx = 22 * scale
        ry = 14 * scale
        # bn7arak el center fo2 w shemal shwaya 3shan el light source
        shift_x = (i + 1) * 1.6
        shift_y = (i + 1) * 1.1

        canvas.create_oval(
            (x - shift_x) - rx, (center_y - shift_y) - ry,
            (x - shift_x) + rx, (center_y - shift_y) + ry,
            fill=color, outline=""
        )

WORKER_COLORS = {0: ("#F2C14E", "#8A6418"), 1: ("#D64550", "#7A1F28")}

def draw_worker(canvas, row, column, player, height):
    x, y = cell_to_screen(row, column)
    ground_y = y + TILE_HEIGHT // 2 - stack_height(min(height, 3))
    fill, edge = WORKER_COLORS[player]
    canvas.create_oval(x - 22, ground_y - 8, x + 22, ground_y + 9, fill="#26302a", outline="")
    canvas.create_oval(x - 15, ground_y - 36, x + 15, ground_y + 2, fill=fill, outline=edge)
    canvas.create_oval(x - 10, ground_y - 54, x + 10, ground_y - 34, fill=fill, outline=edge)

def draw_cell(canvas, state, cell):
    row, column = divmod(cell, BOARD_SIZE)
    color = "#4A6B53" if (row + column) % 2 == 0 else "#3B2F2F"
    canvas.create_polygon(tile_corners(row, column), fill=color, outline="#2A2222")
    height = state.heights[cell]
    for level in range(1, min(height, 3) + 1):
        draw_block(canvas, row, column, level)
    if height == DOME:
        draw_dome(canvas, row, column)
    owner = state.occupancy[cell]
    if owner != EMPTY:
        draw_worker(canvas, row, column, owner, height)

#lel placement phase, human placement
def draw_placement(canvas, taken):
    canvas.delete("all")
    for cell in range(CELL_COUNT):
        row, column = divmod(cell, BOARD_SIZE)
        color = "#4A6B53" if (row + column) % 2 == 0 else "#3B2F2F"
        canvas.create_polygon(tile_corners(row, column), fill=color, outline="#2A2222")
    for index, cell in enumerate(taken):
        row, column = divmod(cell, BOARD_SIZE)
        draw_worker(canvas, row, column, index %2, 0)

def draw_board(canvas, state):
    canvas.delete("all") #m3 kol new move ems7 el canvas kollo w ebny mn gdeed
    for cell in range(CELL_COUNT):
        draw_cell(canvas, state, cell)


HIGHLIGHT_OPTION = "#5CE1E6"
HIGHLIGHT_CHOSEN = "#FF9F1C"

def outline_cell(canvas, state, cell, color, inset):
    row, column = divmod(cell, BOARD_SIZE)
    level = min(state.heights[cell], 3)
    factor = inset * LEVEL_SCALE.get(level, 1.0)
    corners = scale_corners(tile_corners(row, column), factor)
    corners = lift(corners, stack_height(level))
    canvas.create_polygon(corners, fill="", outline=color, width=3)

def draw_highlights(canvas, state, options, chosen):
    for cell in chosen:
        outline_cell(canvas, state, cell, HIGHLIGHT_CHOSEN, 0.85)
    for cell in options:
        outline_cell(canvas, state, cell, HIGHLIGHT_OPTION, 0.65)