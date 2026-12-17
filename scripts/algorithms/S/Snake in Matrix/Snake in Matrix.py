# Runtime: 3 ms (Top 33.55%) | Memory: 19.30 MB (Top 23.96%)

class Solution:
    def finalPositionOfSnake(self, gridSize: int, commands: List[str]) -> int:
        x, y = 0, 0
        for command in commands:
            if command == "UP":
                x -= 1
            elif command == "DOWN":
                x += 1
            elif command == "RIGHT":
                y += 1
            elif command == "LEFT":
                y -= 1

        return (x * gridSize) + y
