class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        track = {}

        for i in range(len(nums)):
            if nums[i] in track.keys():
                return True
            else :
                track[nums[i]] = 1

        return False
