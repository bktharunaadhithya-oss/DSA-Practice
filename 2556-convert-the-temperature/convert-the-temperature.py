class Solution(object):
    def convertTemperature(self, c):
        """
        :type celsius: float
        :rtype: List[float]
        """
        k=c+273.15
        f=c*1.8+32
        return [k,f]