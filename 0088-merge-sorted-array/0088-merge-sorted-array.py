class Solution:
    def merge(self, n1: list[int], m: int, n2: list[int], n: int) -> None:
        n1[m:]=n2
        n1.sort()
        return n1