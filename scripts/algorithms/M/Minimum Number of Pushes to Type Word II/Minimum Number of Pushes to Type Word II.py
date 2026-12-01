# Runtime: 184 ms (Top 33.42%) | Memory: 19.70 MB (Top 95.69%)

class Solution:
    def minimumPushes(self, input_text: str) -> int:
        # Count letter occurrences
        letter_counts = [0] * 26
        for char in input_text:
            letter_counts[ord(char) - ord('a')] += 1

        # Sort counts in descending order
        sorted_counts = sorted(letter_counts, reverse=True)

        total_key_presses = 0
        for index, count in enumerate(sorted_counts):
            if count == 0:
                break
            total_key_presses += (index // 8 + 1) * count

        return total_key_presses
