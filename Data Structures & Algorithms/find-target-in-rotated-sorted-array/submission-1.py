class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        [3,4,5,6,1,2], target = 1
        l
             m
                    r
        if m < r: right in order
             check if m < target < r:
                yes: search right
            else:
                search left
        else: right not in order
            check if target in order left: l < target < m:
                if yes: search left,
            else:
                search right
        """
        l, r = 0, len(nums) - 1

        while l <= r:
            m = l + (r-l)//2
            print(m, nums[m])
            if nums[m] == target:
                return m
            elif nums[m] < nums[r]:
                # if nums[m] < target < nums[r]: # search right; bug: need to check r as well
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else: # search lect
                    r = m - 1
            else: # nums[m] > nums[r]: right not in order
                # if nums[l] < target < nums[m]: # search left; bug: need to check l val!
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
        return -1
                










