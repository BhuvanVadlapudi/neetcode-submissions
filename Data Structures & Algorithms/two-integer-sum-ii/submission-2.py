class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        #BruteForce
        
        '''for l in range(len(numbers)-1):
            for r in range(l+1,len(numbers)):
                if(numbers[l] + numbers[r] == target):
                    numbers[0] = numbers[l]
                    numbers[1] = numbers[r]
                    break
        return numbers[:2]'''

        hash_map={}
        length=len(numbers)
        for index in range(1,length+1):
            search=target - numbers[index-1]
            if search in hash_map:
                return [hash_map[search],index]
            else:
                hash_map[numbers[index-1]]=index
