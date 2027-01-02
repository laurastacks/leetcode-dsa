class Solution:
    def isPalindrome(self, x: int) -> bool:
        """Check whether x reads the same forward and backward.

        Problem: LeetCode 9 - Palindrome Number
        Difficulty: Easy
        Pattern: String manipulation

        Approach:
            Convert x to a string and compare it with its reverse. A negative
            number includes a minus sign, so it cannot match its reverse.

        Time: O(d), where d is the number of digits in x.
        Space: O(d), for the string representation and its reverse.

        Edge cases:
            Zero and single-digit nonnegative numbers are palindromes. Negative
            numbers and positive numbers ending in zero are not.
        """
        digits = str(x)
        return digits == digits[::-1]
