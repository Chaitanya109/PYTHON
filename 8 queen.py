def solve_n_queens(n=8):
    solutions = []
    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col
    board = [-1] * n  # board[r] = column index of queen in row r

    def place(row):
        if row == n:
            # record a copy of the board (list of column indices)
            solutions.append(board.copy())
            return
        for c in range(n):
            if c in cols or (row - c) in diag1 or (row + c) in diag2:
                continue
            # place queen
            board[row] = c
            cols.add(c)
            diag1.add(row - c)
            diag2.add(row + c)

            place(row + 1)

            # backtrack
            cols.remove(c)
            diag1.remove(row - c)
            diag2.remove(row + c)
            board[row] = -1

    place(0)
    return solutions

def pretty_print(solution):
    n = len(solution)
    lines = []
    for r in range(n):
        row = ['.'] * n
        row[solution[r]] = 'Q'
        lines.append(' '.join(row))
    return '\n'.join(lines)

if __name__ == "__main__":
    sols = solve_n_queens(8)
    print(f"Found {len(sols)} solutions.\n")
    # Print first 3 solutions as examples
    for i, sol in enumerate(sols[:3], start=1):
        print(f"Solution {i} (columns per row): {sol}")
        print(pretty_print(sol))
        print()
