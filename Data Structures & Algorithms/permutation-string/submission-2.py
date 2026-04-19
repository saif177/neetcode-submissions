class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
            if len(s1) > len(s2): return False

            s1Count = Counter(s1)
            right = len(s1)
            for i in range(len(s2)):
                left = i
                s2Count = Counter(s2[i: right + i])
                if s1Count == s2Count:
                    return True
            return False