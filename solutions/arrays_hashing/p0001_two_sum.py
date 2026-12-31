class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """Return indices for the pair in nums whose values sum to target.

        Problem: LeetCode 1 - Two Sum
        Difficulty: Easy
        Pattern: Hash map

        Approach:
            Store each value's index while scanning. For the current value,
            check whether target - value was already seen.

        Time: O(n)
        Space: O(n)

        Edge cases:
            Handles duplicate values, negative values, and a single matching pair
            when the input is guaranteed to contain a solution.
        """
        indices_by_value: dict[int, int] = {}

        for index, value in enumerate(nums):
            complement = target - value
            if complement in indices_by_value:
                return [indices_by_value[complement], index]
            indices_by_value[value] = index

        return []
