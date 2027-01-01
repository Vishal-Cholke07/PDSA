class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # The centre is in every edge, so it's the node shared by the first two
        a, b = edges[0]
        return a if a in edges[1] else b