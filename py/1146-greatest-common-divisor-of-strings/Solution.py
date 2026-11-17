class Solution(object):
    def gcdOfStrings(self, str1, str2):
        a=len(str1)
        b=len(str2)
        if str1+str2==str2+str1:
            while b!=0:
                a,b=b,a%b
            return str1[:a]
        else:
            return ""
