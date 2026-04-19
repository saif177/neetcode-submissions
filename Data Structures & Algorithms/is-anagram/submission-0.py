class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False

        firstMp = {}
        secMp = {}

        #first hashset
        for i in range(len(s)):
            if s[i] in firstMp:
                firstMp[s[i]] += 1
            else:
                firstMp[s[i]] = 1
        #second hashset       
        for j in range(len(t)):
            if t[j] in secMp:
                secMp[t[j]] += 1
            else:
                secMp[t[j]] = 1

        for key, val in firstMp.items():
            if key not in secMp or val != secMp[key]:
                return False
        return True
      



      