class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        idea: hold array of left prod of element and anther array of right prod of elem and
        multiply indicies into result

        '''

        res = [0] * len(nums)
        leftProd = [1] * len(nums)
        rightProd = [1] * len(nums)

        #fill in leftProd
        for i in range(1,len(nums)):
            leftProd[i] = nums[i-1]*leftProd[i-1]
        
        #fill in right Prod
        for i in range(len(nums)-2,-1,-1):
            rightProd[i] = nums[i+1] * rightProd[i+1]

        for i in range(len(nums)):
            res[i] = leftProd[i] * rightProd[i]

        return res
