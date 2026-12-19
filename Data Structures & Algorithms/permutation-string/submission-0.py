class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1Count = {}
        window = {}

        
        for c in s1:
            s1Count[c] = 1 + s1Count.get(c, 0)

        
        for i in range(len(s1)):
            window[s2[i]] = 1 + window.get(s2[i], 0)

        if window == s1Count:
            return True

        left = 0

        
        for right in range(len(s1), len(s2)):

            
            window[s2[right]] = 1 + window.get(s2[right], 0)

            
            window[s2[left]] -= 1

            if window[s2[left]] == 0:
                del window[s2[left]]

            left += 1

            if window == s1Count:
                return True

        return False
        