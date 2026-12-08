class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        [3,4,5,6,1,2] if it was rotated 4 times.
         l
             m     
                    r
        -check if right is in order: m < r:
            if inorder: check left 
        - else: not in order: where min and peak appear
        45678123
        * 如果不是inordered: min 肯定会有
        如果右边不是正常排序：m > right : min 在右边: l = m
        如果右边是正常排序：m < right: min在左边: r = m
        """
        l, r = 0, len(nums)-1
        while l < r: # bug: 这里 不能用 <= (find target), but 这里没有 target, 所以思路变成：不断缩小区间，始终保证最小值在 [l, r] 里面，直到只剩一个元素。
            m = l + (r-l)//2

            if nums[m] > nums[r]: # move up， m 肯定不是最大的 可以忽略
                l = m + 1
            else:
                r = m

        return nums[l]
