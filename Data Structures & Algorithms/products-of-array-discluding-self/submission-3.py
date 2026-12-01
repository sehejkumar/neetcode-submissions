class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        idea: hold array of left prod of element and anther array of right prod of elem and
        multiply indicies into result

        '''

        #optimal version holds no arrays besides res

        res = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix*=nums[i]
        return res




