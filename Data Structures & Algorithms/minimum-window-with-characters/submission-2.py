class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        s = "OUZODYXAZV", t = "XYZ"
             l
              r

        win_counter = {}
        t_counter = Counter(t)

        have: 0
        need: len(t_counter); unique char required counts

        if c in t_counter:
            if so: update t_counter[c] += 1
            else: skip

                if win_counter[c] == t_counter[c]:
                    have += 1
        
            (shrink l side to get min win)
            while l <= r and have == need:
                check min win_size = r-l+1: if smaller: update res = s[l:r+1]
                remove win_counter -= 1
                
                check if win_counter[s[l]] == t_counter[s[l]]:
                    if not: have -= 1
                l += 1
            
                

        TC: O(N)
        SC: O(N)



"OUZODYXAZV", t = "XYZ"
   l
         r
        """
        res = ""
        curr_min = float("inf")
        win_counter, t_counter = collections.defaultdict(int), collections.Counter(t)
        have, need = 0, len(t_counter)
        l = 0

        for r in range(len(s)):
            if s[r] in t_counter: 
                win_counter[s[r]] += 1 # Z:0, Y:1, X:1

                # check need and have
                if win_counter[s[r]] == t_counter[s[r]]: #have: 2
                    have += 1

            # else: skip
                
            while l <= r and have == need: 
                if r-l + 1 < curr_min: # 6-0+1 < inf = 7
                    curr_min = r-l + 1
                    res = s[l: r+1] #s[0:7]

                if s[l] in t_counter: # 
                    win_counter[s[l]] -= 1 
                    if win_counter[s[l]] < t_counter[s[l]]:
                        have -= 1 
                l += 1

        return res