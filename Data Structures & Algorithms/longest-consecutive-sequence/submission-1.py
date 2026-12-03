class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNums = set(nums)
        res = 0
        
        for currNum in setNums:
            if (currNum - 1) not in setNums:
                currLongest = 1
                while (currNum + currLongest) in setNums:
                    currLongest+=1
                res = max(res,currLongest)
        return res
