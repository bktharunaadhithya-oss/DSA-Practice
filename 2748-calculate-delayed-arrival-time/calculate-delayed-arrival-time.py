class Solution(object):
    def findDelayedArrivalTime(self, a, d):
        """
        :type arrivalTime: int
        :type delayedTime: int
        :rtype: int
        """
        return (a+d) % 24