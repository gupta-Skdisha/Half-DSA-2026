class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        
        if n > m:
            return False
        
        # pref[i] = smallest index in t needed to match s[:i]
        # (i.e. next available index in t after matching s[:i])
        pref = [m + 1] * (n + 1)
        pref[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i + 1] = j + 1
                j += 1
            else:
                break
                
        # Check if s is already a subsequence of t (0 replacements)
        if pref[n] <= m:
            return True
            
        # suff[i] = largest index in t needed to match s[i:]
        # (i.e. largest index in t before the match of s[i:])
        suff = [-2] * (n + 1)
        suff[n] = m - 1
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j - 1
                j -= 1
            else:
                break
                
        # Try replacing s[i] for each index i from 0 to n - 1
        # We need at least one character in t between pref[i] and suff[i + 1]
        for i in range(n):
            if pref[i] <= suff[i + 1]:
                return True
                
        return False
