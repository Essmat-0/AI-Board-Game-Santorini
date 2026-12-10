import tkinter as tk
from core.game import BOARD_SIZE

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

if __name__ == "__main__":
    window = tk.Tk()
    canvas = tk.Canvas(window, width=1000, height=600, bg='#1e2a38')
    canvas.pack()
    for row in range(BOARD_SIZE):
        for column in range(BOARD_SIZE):
            color = "#e8dcc0" if (row + column) % 2 == 0 else "#d4c4a0"
            canvas.create_polygon(tile_corners(row,column), fill=color, outline="#8a7a58")
    window.mainloop()