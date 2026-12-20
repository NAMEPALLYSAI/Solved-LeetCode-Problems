class Solution:
    def sortedSquares(self, n: list[int]) -> list[int]:
        new=[0] * len(n)
        index = len(n)-1
        l=0
        r=len(n)-1
        while l<=r:
            left = n[l] ** 2
            right = n[r] ** 2
            if left > right:
                new[index] = left
                l+=1
            else:
                new[index] =  right
                r-=1
            index-=1
        return new
        