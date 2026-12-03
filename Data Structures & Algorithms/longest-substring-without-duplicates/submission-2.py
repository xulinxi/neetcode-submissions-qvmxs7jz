class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        "zxyzxyz"
         l
          r

        charSet = z, x, ...
        for every r's char, if in charSet, then shrink the window (l += 1 while updating charSet) until no dup
        update maxSize vs currSize

        python syntax:
        set remove
        set.remove(item)
        """
        charSet = set()
        l = 0
        maxSize = 0

        for r in range(len(s)):
            c = s[r]
            while l < r and c in charSet:
                charSet.remove(s[l])
                l += 1

            # bug! 没有更新charSet！
            charSet.add(c)
            currSize = r-l+1
            maxSize = max(currSize, maxSize)


        return maxSize