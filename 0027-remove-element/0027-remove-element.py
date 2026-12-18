class Solution:
    def removeElement(self, n: list[int], val: int) -> int:
        l=0
        r=len(n)-1
        while l <= r:
            if n[l] == val and n[r] != val:
                n[l]=n[r]
                l+=1
                r-=1
            elif n[l]!=val:
                l+=1
            else:
                r-=1
        return l