class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        
        quadraples = []
        for i in range(len(nums)):
            if(i > 0 and nums[i] == nums[i-1]):
                continue
            j = i + 1
            for j in range(i+1, len(nums)):
                if(j > i + 1 and nums[j] == nums[j-1]):
                    continue
                k = j + 1
                l = len(nums) - 1
                while(k<l and k<len(nums) and l<len(nums)):
                    value = nums[i] + nums[j] + nums[k] + nums[l]
                    if(value < target):
                        k += 1
                    elif(value > target):
                        l -= 1
                    else:
                        quadraple = [nums[i],nums[j],nums[k],nums[l]]
                        quadraples.append(quadraple)
                        k += 1
                        l -= 1
                        while(k<l and nums[k] == nums[k-1]):
                            k += 1
                        while(k<l and nums[l] == nums[l+1]):
                            l -= 1
        return quadraples

        
