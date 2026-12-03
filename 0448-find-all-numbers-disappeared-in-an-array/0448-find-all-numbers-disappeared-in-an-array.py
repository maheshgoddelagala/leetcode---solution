class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        k =[]
        l = []
        for i in range(1,len(nums)+1):
            l.append(i)
        s = set(nums)
        for  x in l:
            if x not in s:
                k.append(x)
        return k