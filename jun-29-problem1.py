# 1480. Running Sum of 1d Array
class Solution(object):
    def runningSum(self, nums):
        output = []
        current_sum = 0

        for num in nums:
            current_sum += num
            output.append(current_sum)
        return output 