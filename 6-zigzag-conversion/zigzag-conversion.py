
class Solution:
    def convert(self, s: str, numRows: int) -> str:

        # If there is only one row, return the original string
        if numRows == 1:
            return s

        # Create an empty list for storing each row
        rows = [''] * numRows

        # Start from the first row
        currentRow = 0

        # Initially, move in the downward direction
        direction = 1

        # Traverse each character in the string
        for ch in s:

            # Add the current character to its row
            rows[currentRow] += ch

            # If we reach the first row, move downward
            if currentRow == 0:
                direction = 1

            # If we reach the last row, move upward
            elif currentRow == numRows - 1:
                direction = -1

            # Move to the next row based on direction
            currentRow += direction

        # Join all rows to get the final converted string
        return ''.join(rows)
