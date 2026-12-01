class Solution:
    def isPalindrome(self, s: str) -> bool:
        count = []
        s = s.lower()

        for i in s:
            if i.isalnum():
                count.append(i)
        
        l = 0
        r = len(count) - 1

        while l < r:
            if count[l] == count[r]:
                l += 1
                r -= 1
            else:
                return False 
        return True 