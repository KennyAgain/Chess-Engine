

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

class Piece:

    def __init__(self,x,y,type,color):
        self.x,self.y = x,y
        self.type = type
        self.color = color
        self.captured = False
        self.moved = False #usefull for casteling
        self.double_step = False #for the enpasant rule for the pawn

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

    def rook_moves(self,piece):
        rook_moves = []
        for sign  in range(-1,2,2): #just flips the sign once
            for dx in range(1,8):
                if self.in_bounds(piece.x+dx*sign,piece.y):
                    field_ahead = self.board[piece.x+dx*sign][piece.y]
                    if field_ahead != 0: 
                        if self.pieces[field_ahead-1].color != piece.color: #if the next piece is of the opposite color you can take but then the move is over
                            rook_moves.append((piece.x+dx*sign,piece.y))
                        break
                    else:
                        rook_moves.append((piece.x+dx*sign,piece.y))

        for sign  in range(-1,2,2): #just flips the sign once
            for dy in range(1,8):
                if self.in_bounds(piece.x,piece.y+dy*sign):
                    field_ahead = self.board[piece.x][piece.y+dy*sign]
                    if field_ahead != 0: 
                        if self.pieces[field_ahead-1].color != piece.color: #if the next piece is of the opposite color you can take but then the move is over
                            rook_moves.append((piece.x,piece.y+dy*sign))
                        break
                    else:
                        rook_moves.append((piece.x,piece.y+dy*sign))

        print(rook_moves)
        return rook_moves

    def move_gen(self,piece):

        if piece.type == ROOK:
            return self.rook_moves(piece)
        else:
            return (4,4)



    def valid_move(self,piece,x,y):
        return (x,y) in self.move_gen(piece)

    def move(self,piece_index,x,y):
        #Tries a move on the board and returns a success flag
        piece = self.pieces[piece_index-1]
        org_x,org_y = piece.x,piece.y
        if not org_x == x or not org_y == y: #sanity check that piece is acctually moved
            if self.valid_move(piece,x,y):
                self.board[org_x][org_y] = 0
                if self.board[x][y] != 0:
                    self.pieces[self.board[x][y]-1].captured = True
                self.board[x][y] = piece_index
                piece.x = x; piece.y = y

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