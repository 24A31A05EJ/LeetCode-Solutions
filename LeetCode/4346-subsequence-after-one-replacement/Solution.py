class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # Helper to check if a is a subsequence of b
        def is_subseq(a: str, b: str) -> bool:
            j = 0
            for ch in b:
                if j < len(a) and a[j] == ch:
                    j += 1
            return j == len(a)

        if is_subseq(s, t):
            return True

        # pref[i] = smallest index in t after matching s[0..i-1]
        # (meaning s[0..i-1] is matched within t[0 .. pref[i]-1])
        pref = [-1] * n
        j = 0
        for i in range(n):
            pref[i] = j
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                # s[i] cannot be matched, so no valid prefix exists for i+1..n-1
                for k in range(i + 1, n):
                    pref[k] = -1
                break
            j += 1

        # suff[i] = largest index in t available before matching s[i+1..n-1]
        # (meaning s[i+1..n-1] is matched within t[suff[i]+1 .. m-1])
        suff = [-1] * n
        k = m - 1
        for i in range(n - 1, -1, -1):
            suff[i] = k
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k < 0:
                for idx in range(i - 1, -1, -1):
                    suff[idx] = -1
                break
            k -= 1

        for i in range(n):
            if pref[i] != -1 and suff[i] != -1 and pref[i] <= suff[i]:
                return True

        return False