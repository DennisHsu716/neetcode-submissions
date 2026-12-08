class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        res = []
        for i in s:
            if i.isalnum():
                res.append(i)
        
        l = 0
        r = len(res) - 1

        while l < r:
            if res[l] == res[r]:
                l += 1
                r -= 1
            else:
                return False 
        return True 