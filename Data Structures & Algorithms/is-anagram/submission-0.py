class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_l = {}
        t_l = {}
        for letter in s:
            if letter in s_l:
                s_l[letter] += 1
            else:
                s_l[letter] = 1

        for letter in t:
            if letter in t_l:
                t_l[letter] += 1
            else:
                t_l[letter] = 1
        
        return s_l == t_l