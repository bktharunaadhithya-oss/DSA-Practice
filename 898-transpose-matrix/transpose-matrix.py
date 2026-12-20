class Solution(object):
    def transpose(self, m):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
        return [list(r) for r in zip(*m)]