moves = ["2m","2c","1m","1c","1m1c"]
def boat_moves(moves):
    validMoves = []
    for move in moves:
        if move in ["2m", "2c", "1m", "1c", "1m1c"]:
            validMoves.append(move)
    return validMoves
print(boat_moves(moves))