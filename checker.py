Coordinate = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

board = []

black_r = -1
black_c = -1


for r in range(8):
    row = list(map(int, input().split()))
    board.append(row)

    for c in range(8):
        if row[c] == 2:
            black_r, black_c = r, c


def max_captures(r, c):
    captures = 0

    for dr, dc in Coordinate:
        mid_row, mid_column = r + dr, c + dc
        target_row, target_column = r + 2 * dr, c + 2 * dc

        if not (0 <= target_row < 8 and 0 <= target_column < 8):
            continue

        if board[mid_row][mid_column] != 1:
            continue
        
        if board[target_row][target_column] != 0:
            continue

        board[mid_row][mid_column] = 0
        board[r][c] = 0
        board[target_row][target_column] = 2

        captures = max(captures, max_captures(target_row, target_column) + 1)

        board[mid_row][mid_column] = 1
        board[r][c] = 2
        board[target_row][target_column] = 0

    return captures

print(max_captures(black_r, black_c))