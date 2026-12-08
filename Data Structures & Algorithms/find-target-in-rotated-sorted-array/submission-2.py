class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        nums = [3,4,5,6,1,2], target = 1

        [3,4,5,6,1,2]
               l
                    r
                  m

        while l <= r:
        check if m == target
        check r is order: nums[m] < nums[r]
            check if target in right: m < target <= r
            else: check left
        if r not ordered: check target in left: l <= target < m
        else: check right

        TC: O(logn)
        SC: O(1)
        """
        l, r = 0, len(nums)-1 

        while l <= r:
            m = l + (r-l) // 2 # 2
            if nums[m] == target:
                return m

            elif nums[m] < nums[r]: # ordered right
                if nums[m] < target <= nums[r]: # check right
                    l = m + 1
                else: # check left
                    r = m - 1

            else: # ordered left
                if nums[l] <= target < nums[m]: # check left
                    r = m - 1
                else: # check right
                    l = m + 1 # [6, 1, 2]
        return -1