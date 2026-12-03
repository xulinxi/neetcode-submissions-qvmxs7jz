class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        s = "XYYX", k = 2
            
        "XYYX"
         l
          r
        r - for loop: update charCount
        charCount = X: 1, Y = 1
        currWin - mostFrequent count <= k: update length
        else: l += 1 (shrinks window)
        
        maxWin = 0
        currWin = r-l+1

        python syntax on max, and lambda
        most_frequent_item = max(charCount.items(), key=lambda x:x[1])
        top_key = max(counts, key=counts.get)
        highest_count = max(charCount.values())

        max(d.values())
        max(d, key=d.get)

        lambda arguments: expression
        ex: lambda x: x * 2

        bug!!! 更新l 和charSet 顺序反了

        """
        l = 0
        charSet = collections.defaultdict(int)
        maxWin = 0

        for r in range(len(s)): # 2
            charSet[s[r]] += 1 # A: 1, B: 1
            currWin = r - l + 1 # 2-1+1=2
            mostFrequent = max(charSet.values()) # 1

            # print(l, r, maxWin, currWin - mostFrequent)
            while currWin - mostFrequent > k: # 2 - 1 > 1
                # print(l, r, maxWin)
                charSet[s[l]] -= 1 # 
                l += 1 # 2
                currWin = r-l+1 # 1-1+1=1
                
                mostFrequent = max(charSet.values()) #1

            maxWin = max(maxWin, currWin) # 1
            # print(l, r, maxWin) #

        return maxWin


















