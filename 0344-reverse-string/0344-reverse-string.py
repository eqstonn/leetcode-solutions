class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        iterations = len(s) // 2
        right = -1
        
        for i in range(iterations):
            s[i], s[right] = s[right], s[i]
            right -=1



