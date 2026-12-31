class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapNum = {}
        for i in range(len(nums)):
            n = target - nums[i]
            if n in mapNum:
                return [mapNum[n], i]
            mapNum[nums[i]] = i
        return []