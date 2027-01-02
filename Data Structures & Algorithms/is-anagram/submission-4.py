class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        solutionS = {}
        solutionT = {}

        for i in range(len(s)):
            solutionS[s[i]] = 1 + solutionS.get(s[i], 0)
            solutionT[t[i]] = 1 + solutionT.get(t[i], 0)
        for key in s:
            if solutionS[key] != solutionT.get(key, 0):
                return False

        return True
