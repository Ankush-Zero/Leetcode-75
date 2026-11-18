class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        max_=max(candies)
        result=[]
        for kid in candies:
            if kid+extraCandies>=max_:
                result.append(True)
            else:
                result.append(False)

        return result
