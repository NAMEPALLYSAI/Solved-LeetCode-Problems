class Solution:
    def sortedSquares(self, n: list[int]) -> list[int]:
        new=[]
        l=0
        r=len(n)-1
        while l<=r:
            left = n[l] ** 2
            right = n[r] ** 2
            if left < right:
                new.append(left)
                l+=1
            elif left > right:
                new.append(right)
                r-=1
            elif left == right:
                new.append(left)
                l+=1
        new.sort()
        return new
        