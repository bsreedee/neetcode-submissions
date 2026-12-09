class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        if len(s) == 0 and len(t) == 0:
            return True
        
        s_l = {}
        t_l = {}

        for letter in s:
            s_l[letter] = s_l.get(letter, 0) + 1

        for letter in t:
            t_l[letter] = t_l.get(letter,0) + 1
        
        for key, val in s_l.items():
            if val != t_l.get(key):
                return False
        
        return True