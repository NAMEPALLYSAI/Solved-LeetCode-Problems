class Solution:
    def plusOne(self, n: list[int]) -> list[int]:
        r=len(n)-1
        while r >= 0:
            if n[r] == 9:
                 n[r] = 0  
                 r-=1             
            else:
                n[r]=n[r]+1
                return n
        return [1] + n