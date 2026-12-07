class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        s_counter:O:1, U: 1
        t_counter: (expected matach)X:1, Y:1, Z:1

        need (match count requirement for each char): ex:XYZ: 3
        have:0

        "OUZODYXAZV" 
         l
           r

        "XYZ"

        have: 1
        l = 0
        for r in range(len(s)):

        如果 s_counter[s] in t_counter, check if s_counter[s] == t_counter[s], if the same, update have += 1; if have == need: need to shrink windows (l += 1)
            if have == need after window shrinking: update min_window
            else: r continue expanding until have == need


        s = "OUZODYXAZV", t = "XYZ"
               l
                   r

        """
        s_counter, t_counter = collections.defaultdict(int), collections.Counter(t)
        have, need = 0, len(t_counter) # 
        l = 0
        res = ""
        min_window = float("inf") # 7

        for r in range(len(s)):
            if s[r] in t_counter:
                s_counter[s[r]] += 1 #{a:1}
                if s_counter[s[r]] == t_counter[s[r]]: # true
                    have += 1 # have: 1
                while l <= r and have == need: # True

                    # update position if meet condition
                    # min_window = min(min_window, r-l+1) # 6-0+1 = 7
                    if r-l+1 < min_window:
                        min_window = r-l+1
                        res = s[l:r+1]

                    # before move up l position; update its counter
                    if s[l] in t_counter:  #
                        s_counter[s[l]] -= 1
                        if s_counter[s[l]] < t_counter[s[l]]:
                            have -= 1
                    l += 1
                    
        return res
                    















        





