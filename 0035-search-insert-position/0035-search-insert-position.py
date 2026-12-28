class Solution:
    def searchInsert(self, n: list[int], target: int) -> int:
        l=0
        while l < len(n):
            if n[l] == target:
                return l 
            elif n[l] > target:
                return l
            else:
                l+=1
        return len(n)

            


        