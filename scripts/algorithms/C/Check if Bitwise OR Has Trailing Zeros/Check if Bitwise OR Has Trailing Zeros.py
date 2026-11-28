# Runtime: 19 ms (Top 12.73%) | Memory: 19.10 MB (Top 65.91%)

class Solution:
    # Function to check if there exist two numbers in the given array `nums`
    # such that their bitwise OR operation results in a number with trailing zeros.
    def hasTrailingZeros(self, nums: List[int]) -> bool:
        n = len(nums) # Number of elements in the list `nums`

        # Iterate through the list
        for i in range(n):
            # Check if any pair of elements' bitwise OR results in a number with trailing zeros (even number)
            for j in range(n):
                if i != j and (nums[i] | nums[j]) % 2 == 0:
                    return True # Return True if such a pair is found

        return False # Return False if no such pair is found
