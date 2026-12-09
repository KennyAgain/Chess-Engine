

#Define piece indexs
KING = 1 
QUEEN = 2
BISHOP = 3
KNIGHT = 4
ROOK = 5
PAWN = 6
#Define colour
WHITE = 0
BLACK = 1
ALL = 2

class Piece:

    def __init__(self,x,y,type,color):
        self.x,self.y = x,y
        self.type = type
        self.color = color
        self.captured = False
        self.moved = False #usefull for casteling
        self.double_step = False #wheter the pawn just moved two steps

class Board:

    def __init__(self):
        self.board = self.get_empty_board() #create an empty 8x8 board
        self.pieces = []

        self.set_default_board_state()
        print(self.board)

    def in_bounds(self,x,y):
        if x < 8 and x >= 0:
            if y < 8 and y >= 0:
                return True
        return False

    def knight_moves(self, piece):
        knight_moves = []

        directions = [(1,2),(-1,2),(1,-2),(-1,-2),(2,1),(-2,1),(2,-1),(-2,-1)]

        for dx,dy in directions:
            x,y = piece.x + dx, piece.y +dy

            if not self.in_bounds(x, y):
                continue

            field_ahead = self.board[x][y]

            if field_ahead != 0:
                target_piece = self.pieces[field_ahead - 1]

                if target_piece.color != piece.color:
                    knight_moves.append((x, y))
                    
                # Stop if there is any piece in the way
                continue
            knight_moves.append((x,y))
        return knight_moves
                

    def pawn_moves(self, piece):
        pawn_moves = []
    
        dir_y = 1 if piece.color == WHITE else -1
        start_row = 1 if piece.color == WHITE else 6
        promotion_row = 7 if piece.color == WHITE else 0
    
        #Forward movement
        x = piece.x
        y = piece.y + dir_y
    
        if self.in_bounds(x, y) and self.board[x][y] == 0:
            pawn_moves.append((x, y))
    
            # 2. Double-step movement (only from starting row)
            double_y = piece.y + 2 * dir_y
    
            if piece.y == start_row and self.board[x][double_y] == 0:
                pawn_moves.append((x, double_y))
    
        #Diagonal captures and en passant
        for dx in [-1, 1]:
            x = piece.x + dx
            y = piece.y + dir_y
    
            if not self.in_bounds(x, y):
                continue
            
            field_ahead = self.board[x][y]
    
            # Normal capture
            if field_ahead != 0:
                target_piece = self.pieces[field_ahead - 1]
    
                if target_piece.color != piece.color:
                    pawn_moves.append((x, y))
            else: #enpasnt check
                opposing_piece = self.pieces[self.board[x][piece.y]-1]
                if opposing_piece.type == PAWN and opposing_piece.double_step:
                    pawn_moves.append((x,y))
    

        return pawn_moves


    def sliding_moves(self, piece):
        sliding_moves = []

        rook_dirs = [(1, 0),(-1, 0),(0, 1),(0, -1)]
        bishop_dirs = [(1,1),(-1,1),(1,-1),(-1,-1)]

        if piece.type == ROOK: directions = rook_dirs
        elif piece.type == BISHOP: directions = bishop_dirs
        elif piece.type == QUEEN: directions = rook_dirs + bishop_dirs

        for dx, dy in directions:
            for distance in range(1, 8):
                x = piece.x + dx * distance
                y = piece.y + dy * distance

                if not self.in_bounds(x, y):
                    break

                field_ahead = self.board[x][y]

                if field_ahead != 0:
                    target_piece = self.pieces[field_ahead - 1]

                    if target_piece.color != piece.color:
                        sliding_moves.append((x, y))

                    # Stop if there is any piece in the way
                    break

                sliding_moves.append((x, y))

        return sliding_moves


    def move_gen(self,piece):

        if piece.type == ROOK or piece.type == BISHOP or piece.type == QUEEN:
            return self.sliding_moves(piece)
        elif piece.type == PAWN:
            return self.pawn_moves(piece)
        elif piece.type == KNIGHT:
            return self.knight_moves(piece)

        return [(0,0)]

    def attacked_squares(self,color=ALL):
        attacked_squares = []

        for piece in self.pieces:
            if piece.color == color or color == ALL and not piece.captured:
                attacked_squares += self.move_gen(piece)
        return attacked_squares

    def opposite_color(self,color):
        if color == WHITE:
            return BLACK
        else:
            return WHITE

    def in_check(self,color):
        #returns true if the king of chosen color is in an attacked square by any piece
        attacked_squares = self.attacked_squares(self.opposite_color(color))
        king = None

        for piece in self.pieces:
            if piece.type == KING and piece.color == color: king = piece

        if not king is None:
            if (king.x,king.y) in attacked_squares:
                return True

        return False

    def valid_move(self,piece,x,y):
        return (x,y) in self.move_gen(piece)

    def move(self,piece_index,x,y):
        #Tries a move on the board and returns a success flag
        piece = self.pieces[piece_index-1]
        org_x,org_y = piece.x,piece.y
        if not org_x == x or not org_y == y: #sanity check that piece is acctually moved
            if self.valid_move(piece,x,y):
                #if a move is made every pawn gets its double step falg removed
                for check_piece in self.pieces:
                    if piece.type == PAWN: check_piece.double_step = False
                if piece.type == PAWN: #if a pawn makes a double step it gets the double step flag
                    if org_y + 2 == y or org_y - 2 == y: piece.double_step = True; print("Double Step")
                self.board[org_x][org_y] = 0
                if self.board[x][y] != 0:
                    self.pieces[self.board[x][y]-1].captured = True
                self.board[x][y] = piece_index
                piece.x = x; piece.y = y
                piece.moved = True

                return True
        return False


    def get_empty_board(self):
        return [[0 for x in range(8)] for y in range(8)]

    def add_piece(self,piece):
        self.pieces.append(piece)
        self.board[piece.x][piece.y] = len(self.pieces)

    def set_default_board_state(self):
        self.board = self.get_empty_board() #create an empty 8x8 board
        self.pieces = []

        for x in range(8):
            self.add_piece(Piece(x,1,PAWN,WHITE))
            self.add_piece(Piece(x,6,PAWN,BLACK))

        #left side
        self.add_piece(Piece(0,0,ROOK,WHITE))
        self.add_piece(Piece(0,7,ROOK,BLACK))
        self.add_piece(Piece(1,0,KNIGHT,WHITE))
        self.add_piece(Piece(1,7,KNIGHT,BLACK))
        self.add_piece(Piece(2,0,BISHOP,WHITE))
        self.add_piece(Piece(2,7,BISHOP,BLACK))

        #right side
        self.add_piece(Piece(7,0,ROOK,WHITE))
        self.add_piece(Piece(7,7,ROOK,BLACK))
        self.add_piece(Piece(6,0,KNIGHT,WHITE))
        self.add_piece(Piece(6,7,KNIGHT,BLACK))
        self.add_piece(Piece(5,0,BISHOP,WHITE))
        self.add_piece(Piece(5,7,BISHOP,BLACK))

        self.add_piece(Piece(3,0,QUEEN,WHITE))
        self.add_piece(Piece(3,7,QUEEN,BLACK))
        self.add_piece(Piece(4,0,KING,WHITE))
        self.add_piece(Piece(4,7,KING,BLACK))

        self.add_piece(Piece(4,4,ROOK,WHITE))