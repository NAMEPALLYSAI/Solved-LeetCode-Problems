class Solution:
    def merge(self, n1: list[int], m: int, n2: list[int], n: int) -> None:
        l=m-1
        r=n-1
        last=len(n1)-1
        while l >= 0 and r >=0:
                if n1[l] > n2[r]:
                    n1[last] = n1[l]
                    l-=1
                else:
                    n1[last] = n2[r]
                    r-=1
                last-=1
        while r >= 0:
            n1[last] = n2[r]
            r-=1
            last-=1
        return n1


