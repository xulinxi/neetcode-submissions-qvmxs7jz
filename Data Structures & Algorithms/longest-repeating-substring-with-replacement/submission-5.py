class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        "AAABABB", k = 1
         l
         r

        dictionary = {X:1, Y:1} k = 2
        max_window = 0

        curr_win = r-l+1
        check curr_win - most_freq <= k: check if need to update max_window
         
        if curr_win - most_freq > k:
            shrink l window

        return max_window
        TC: O(N)
        SC: O(N)

        .most_common()

        "AAABABB", k = 1
            l
              r
        """
        max_win = 0  # 5
        counter = {} # A:1, B:2
        l = 0

        for r in range(len(s)):
            c = s[r] #  B
            if c in counter:
                counter[c] += 1
            else:
                counter[c] = 1

            # shrink l side if > k
            while l <= r and r-l+1 - max(counter.values()) > k: # 5-0+1 - 4 = 2 > k
                counter[s[l]] -= 1
                l += 1

            max_win = max(max_win, r-l+1) # 5


        return max_win












