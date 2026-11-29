# Runtime: 1 ms (Top 59.13%) | Memory: 19.30 MB (Top 13.28%)

class Solution(object):
    def maxFrequencyElements(self, nums):
        freq_counter = Counter(nums)

        max_frequency = max(freq_counter.values())

        max_freq_elements = [num for num, freq in freq_counter.items() if freq == max_frequency]

        total_frequency = max_frequency * len(max_freq_elements)

        return total_frequency
