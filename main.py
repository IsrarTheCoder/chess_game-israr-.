from kivy.app import App
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from rules.pawn import get_valid_moves as pawn_moves
from rules.knight import get_valid_moves as knight_moves
from rules.bishop import get_valid_moves as bishop_moves
from rules.rook import get_valid_moves as rook_moves
from rules.queen import get_valid_moves as queen_moves
from rules.king import get_valid_moves as king_moves

from rules import pawn_moves, knight_moves, bishop_moves, rook_moves, queen_moves, king_moves

class ChessBoard(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tile_size = min(Window.width, Window.height) / 8
        self.board = self.create_initial_board()
        self.draw_board()
        self.add_pieces()

    def draw_board(self):
        with self.canvas:
            for row in range(8):
                for col in range(8):
                    Color(1, 1, 1, 1) if (row + col) % 2 == 0 else Color(0.5, 0.5, 0.5, 1)
                    Rectangle(
                        pos=(col * self.tile_size, row * self.tile_size),
                        size=(self.tile_size, self.tile_size)
                    )

    def create_initial_board(self):
        board = [[None for _ in range(8)] for _ in range(8)]
        piece_order = ["rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook"]

        for col in range(8):
            board[1][col] = ("w", "pawn")
            board[6][col] = ("b", "pawn")
            board[0][col] = ("w", piece_order[col])
            board[7][col] = ("b", piece_order[col])

        return board

    def add_pieces(self):
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    color, name = piece
                    self.add_widget(DraggableImage(
                        source=f"assets/pieces/{color}_{name}.png",
                        size_hint=(None, None),
                        size=(self.tile_size, self.tile_size),
                        pos=(col * self.tile_size, row * self.tile_size),
                        board=self.board,
                        row=row,
                        col=col,
                        piece_color=color,
                        name=name
                    ))

class DraggableImage(Image):
    def __init__(self, board=None, row=None, col=None, piece_color=None, name=None, **kwargs):
        super().__init__(**kwargs)
        self.dragging = False
        self.board = board
        self.row = row
        self.col = col
        self.piece_color = piece_color
        self.name = name

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self.dragging = True
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if self.dragging:
            self.center = touch.pos
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if self.dragging:
            self.dragging = False
            self.snap_to_grid()
            return True
        return super().on_touch_up(touch)

    def snap_to_grid(self):
        tile_size = min(Window.width, Window.height) / 8
        col = int(self.center_x // tile_size)
        row = int(self.center_y // tile_size)

        col = max(0, min(7, col))
        row = max(0, min(7, row))

        legal_moves = []

        if self.name == "pawn":
            legal_moves = pawn_moves(self.board, self.row, self.col, self.piece_color)
        elif self.name == "knight":
            legal_moves = knight_moves(self.board, self.row, self.col, self.piece_color)
        elif self.name == "bishop":
            legal_moves = bishop_moves(self.board, self.row, self.col, self.piece_color)
        elif self.name == "rook":
            legal_moves = rook_moves(self.board, self.row, self.col, self.piece_color)
        elif self.name == "queen":
            legal_moves = queen_moves(self.board, self.row, self.col, self.piece_color)
        elif self.name == "king":
            legal_moves = king_moves(self.board, self.row, self.col, self.piece_color)

        if (row, col) in legal_moves:
            self.row, self.col = row, col
            self.center = ((col + 0.5) * tile_size, (row + 0.5) * tile_size)
        else:
            self.center = ((self.col + 0.5) * tile_size, (self.row + 0.5) * tile_size)

class ChessApp(App):
    def build(self):
        return ChessBoard()

if __name__ == "__main__":
    ChessApp().run()

# from kivy.app import App
# from kivy.uix.image import Image
# from kivy.uix.floatlayout import FloatLayout
# from kivy.core.window import Window
# from kivy.graphics import Color, Rectangle

# from rules.pawn import get_pawn_moves  # Example import – add others similarly

# class ChessBoard(FloatLayout):
#     def __init__(self, **kwargs):
#         super().__init__(**kwargs)
#         self.tile_size = min(Window.width, Window.height) / 8
#         self.board = self.create_initial_board()
#         self.draw_board()
#         self.add_pieces()

#     def draw_board(self):
#         with self.canvas:
#             for row in range(8):
#                 for col in range(8):
#                     Color(1, 1, 1) if (row + col) % 2 == 0 else Color(0.5, 0.5, 0.5)
#                     Rectangle(pos=(col * self.tile_size, row * self.tile_size), size=(self.tile_size, self.tile_size))

#     def create_initial_board(self):
#         board = [[None for _ in range(8)] for _ in range(8)]
#         piece_order = ["rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook"]

#         for col in range(8):
#             board[1][col] = ("w", "pawn")
#             board[6][col] = ("b", "pawn")
#             board[0][col] = ("w", piece_order[col])
#             board[7][col] = ("b", piece_order[col])

#         return board

#     def add_pieces(self):
#         for row in range(8):
#             for col in range(8):
#                 piece = self.board[row][col]
#                 if piece:
#                     color, name = piece
#                     self.add_widget(DraggableImage(
#                         source=f"assets/pieces/{color}_{name}.png",
#                         size_hint=(None, None),
#                         size=(self.tile_size, self.tile_size),
#                         pos=(col * self.tile_size, row * self.tile_size),
#                         board=self.board,
#                         row=row,
#                         col=col,
#                         color=color,
#                         name=name
#                     ))


# class DraggableImage(Image):
#     def __init__(self, board=None, row=None, col=None, color=None, name=None, **kwargs):
#         super().__init__(**kwargs)
#         self.dragging = False
#         self.board = board
#         self.row = row
#         self.col = col
#         self.color = color
#         self.name = name

#     def on_touch_down(self, touch):
#         if self.collide_point(*touch.pos):
#             self.dragging = True
#             return True
#         return super().on_touch_down(touch)

#     def on_touch_move(self, touch):
#         if self.dragging:
#             self.center = touch.pos
#             return True
#         return super().on_touch_move(touch)

#     def on_touch_up(self, touch):
#         if self.dragging:
#             self.dragging = False
#             self.snap_to_grid()
#             return True
#         return super().on_touch_up(touch)

#     def snap_to_grid(self):
#         tile_size = min(Window.width, Window.height) / 8
#         col = int(self.center_x // tile_size)
#         row = int(self.center_y // tile_size)

#         col = max(0, min(7, col))
#         row = max(0, min(7, row))

#         legal_moves = []
#         if self.name == "pawn":
#             from rules.pawn import get_pawn_moves
#             legal_moves = get_pawn_moves(self.board, self.row, self.col, self.color)
#         elif self.name == "knight":
#             from rules.knight import get_knight_moves
#             legal_moves = get_knight_moves(self.board, self.row, self.col, self.color)
#         elif self.name == "bishop":
#             from rules.bishop import get_bishop_moves
#             legal_moves = get_bishop_moves(self.board, self.row, self.col, self.color)
#         elif self.name == "rook":
#             from rules.rook import get_rook_moves
#             legal_moves = get_rook_moves(self.board, self.row, self.col, self.color)
#         elif self.name == "queen":
#             from rules.queen import get_queen_moves
#             legal_moves = get_queen_moves(self.board, self.row, self.col, self.color)
#         elif self.name == "king":
#             from rules.king import get_king_moves
#             legal_moves = get_king_moves(self.board, self.row, self.col, self.color)

#         if (row, col) in legal_moves:
#             self.row, self.col = row, col
#             self.center = ((col + 0.5) * tile_size, (row + 0.5) * tile_size)
#         else:
#             self.center = ((self.col + 0.5) * tile_size, (self.row + 0.5) * tile_size)


# class ChessApp(App):
#     def build(self):
#         return ChessBoard()


# if __name__ == "__main__":
#     ChessApp().run()



# # ye code.2 bhi delete nahi krna hai 

# # from kivy.app import App
# # from kivy.uix.widget import Widget
# # from kivy.uix.image import Image
# # from kivy.uix.floatlayout import FloatLayout
# # from kivy.graphics import Color, Rectangle
# # from kivy.core.window import Window


# # class ChessBoard(FloatLayout):
# #     def __init__(self, **kwargs):
# #         super().__init__(**kwargs)
# #         self.draw_board()
# #         self.add_pieces()

# #     def draw_board(self):
# #         board_size = min(Window.width, Window.height)
# #         tile_size = board_size / 8
# #         with self.canvas:
# #             for row in range(8):
# #                 for col in range(8):
# #                     if (row + col) % 2 == 0:
# #                         Color(1, 1, 1)  # white
# #                     else:
# #                         Color(0.5, 0.5, 0.5)  # gray
# #                     Rectangle(
# #                         pos=(col * tile_size, row * tile_size),
# #                         size=(tile_size, tile_size)
# #                     )

# #     def add_pieces(self):
# #         piece_order = ["rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook"]
# #         board_size = min(Window.width, Window.height)
# #         tile_size = board_size / 8

# #         for i in range(8):
# #             # White major pieces
# #             self.add_widget(DraggableImage(
# #                 source=f"assets/pieces/w_{piece_order[i]}.png",
# #                 size_hint=(None, None),
# #                 size=(tile_size, tile_size),
# #                 pos=(i * tile_size, 0 * tile_size)
# #             ))

# #             # White pawns
# #             self.add_widget(DraggableImage(
# #                 source="assets/pieces/w_pawn.png",
# #                 size_hint=(None, None),
# #                 size=(tile_size, tile_size),
# #                 pos=(i * tile_size, 1 * tile_size)
# #             ))

# #             # Black major pieces
# #             self.add_widget(DraggableImage(
# #                 source=f"assets/pieces/b_{piece_order[i]}.png",
# #                 size_hint=(None, None),
# #                 size=(tile_size, tile_size),
# #                 pos=(i * tile_size, 7 * tile_size)
# #             ))

# #             # Black pawns
# #             self.add_widget(DraggableImage(
# #                 source="assets/pieces/b_pawn.png",
# #                 size_hint=(None, None),
# #                 size=(tile_size, tile_size),
# #                 pos=(i * tile_size, 6 * tile_size)
# #             ))


# # class DraggableImage(Image):
# #     def __init__(self, **kwargs):
# #         super().__init__(**kwargs)
# #         self.dragging = False

# #     def on_touch_down(self, touch):
# #         if self.collide_point(*touch.pos):
# #             self.dragging = True
# #             return True
# #         return super().on_touch_down(touch)

# #     def on_touch_move(self, touch):
# #         if self.dragging:
# #             self.center = touch.pos
# #             return True
# #         return super().on_touch_move(touch)

# #     def on_touch_up(self, touch):
# #         if self.dragging:
# #             self.dragging = False
# #             self.snap_to_grid()
# #             return True
# #         return super().on_touch_up(touch)

# #     def snap_to_grid(self):
# #         board_size = min(Window.width, Window.height)
# #         tile_size = board_size / 8

# #         col = int(self.center_x // tile_size)
# #         row = int(self.center_y // tile_size)

# #         col = max(0, min(7, col))
# #         row = max(0, min(7, row))

# #         self.center = ((col + 0.5) * tile_size, (row + 0.5) * tile_size)


# # class ChessApp(App):
# #     def build(self):
# #         return ChessBoard()


# # if __name__ == "__main__":
# #     ChessApp().run()

# # ye code delete nahi karna hai 

# # from kivy.app import App
# # from kivy.uix.gridlayout import GridLayout
# # from kivy.uix.image import Image
# # from kivy.uix.floatlayout import FloatLayout
# # from kivy.graphics import Color, Rectangle
# # import os

# # # Get absolute base path for image access
# # BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# # class Tile(FloatLayout):
# #     def __init__(self, color, piece=None, **kwargs):
# #         super().__init__(**kwargs)
# #         with self.canvas.before:
# #             Color(*color)
# #             self.rect = Rectangle(pos=self.pos, size=self.size)

# #         self.bind(pos=self.update_rect, size=self.update_rect)

# #         if piece:
# #             image_path = os.path.join(BASE_DIR, "assets", "pieces", piece)
# #             if os.path.exists(image_path):
# #                 self.piece_img = Image(source=image_path, allow_stretch=True, keep_ratio=True)
# #                 self.piece_img.size_hint = (1, 1)
# #                 self.piece_img.pos_hint = {'x': 0, 'y': 0}
# #                 self.add_widget(self.piece_img)
# #             else:
# #                 print("Image not found:", image_path)

# #     def update_rect(self, *args):
# #         self.rect.pos = self.pos
# #         self.rect.size = self.size


# # class ChessBoard(GridLayout):
# #     def __init__(self, **kwargs):
# #         super().__init__(**kwargs)
# #         self.rows = 8
# #         self.cols = 8
# #         self.spacing = 1
# #         self.size_hint = (1, 1)

# #         setup = {
# #             0: ['b_rook.png', 'b_knight.png', 'b_bishop.png', 'b_queen.png', 'b_king.png', 'b_bishop.png', 'b_knight.png', 'b_rook.png'],
# #             1: ['b_pawn.png'] * 8,
# #             6: ['w_pawn.png'] * 8,
# #             7: ['w_rook.png', 'w_knight.png', 'w_bishop.png', 'w_queen.png', 'w_king.png', 'w_bishop.png', 'w_knight.png', 'w_rook.png']
# #         }

# #         for row in range(7, -1, -1):
# #             for col in range(8):
# #                 is_light = (row + col) % 2 == 0
# #                 color = (0.96, 0.87, 0.70, 1) if is_light else (0.65, 0.33, 0.03, 1)

# #                 piece_row = setup.get(row, None)
# #                 piece = piece_row[col] if piece_row else None

# #                 self.add_widget(Tile(color=color, piece=piece))


# # class ChessApp(App):
# #     def build(self):
# #         return ChessBoard()


# # if __name__ == '__main__':
# #     ChessApp().run()
