class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    empty.append((i,j))
                else:
                    num = board[i][j]
                    box = (i//3) * 3 + (j // 3)
                    rows[i].add(num)
                    cols[j].add(num)
                    boxes[box].add(num)
        def solve(pos):
            if pos == len(empty):
                return True
            best = pos
            min_choices = 10
            for p in range(pos,len(empty)):
                r,c = empty[p]
                box = (r//3)*3 + (c//3)
                choices = [
                    num for num in '123456789'
                    if num not in rows[r]
                    and num not in cols[c]
                    and num not in boxes[box]
                ]
                if len(choices) < min_choices:
                    min_choices = len(choices)
                    best = p
                if min_choices == 0:
                    break
            empty[pos],empty[best] = empty[best],empty[pos]
            r,c = empty[pos]
            box = (r//3)*3 + (c//3)
            for num in '123456789':
                if ( num not in rows[r] and num not in cols[c] and num not in boxes[box]):
                    board[r][c] = num
                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[box].add(num)
                    if solve(pos + 1):
                        return True
                    board[r][c] = "."
                    rows[r].remove(num)
                    cols[c].remove(num)
                    boxes[box].remove(num)
            empty[pos],empty[best] = empty[best],empty[pos]
            return False
        solve(0)
