class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        if len(s) == 0 and len(t) == 0:
            return False

        lenDiff = abs(len(s) - len(t)) 
        
        if lenDiff > 1:
            return False

        diff = 0

        i = 0
        j = 0
        while diff < 2 and i < len(s) and j < len(t):
            if s[i] != t[j]:
                diff += 1
                if len(s) < len(t):
                    j += 1
                    continue
                elif len(s) > len(t):
                    i += 1
                    continue
            i+=1
            j+=1

        return diff == 1 or (diff == 0 and lenDiff == 1)
            