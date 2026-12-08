class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        out=[]
        while matrix:
            out+=matrix.pop(0)
            matrix=[list(r) for r in zip(*matrix)][::-1]
        return out