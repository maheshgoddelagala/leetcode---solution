class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        dic = defaultdict(int)
        while n > 0:
            digit = n%10
            dic[digit] += 1
            n //= 10
        result = float('inf')
        min1 = float('inf')
        for key,val in dic.items():
            if val < min1:
                min1 = val
                result = key
            elif val == min1 and key < result:
                result = key
        return result
        
