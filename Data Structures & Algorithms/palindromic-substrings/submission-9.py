class Solution:
    def countSubstrings(self, s: str) -> int:
        start = 0
        count = 0

        for i in range(len(s)):
            left = i
            right = i

            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
                count += 1
            
            odd = left - right - 1

            left = i
            right = i + 1

            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
                count += 1
            
            even = left - right - 1
        return count 