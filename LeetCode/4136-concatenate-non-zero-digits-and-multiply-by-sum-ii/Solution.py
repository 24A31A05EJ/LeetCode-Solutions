from typing import List


class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        m = len(s)

        # Collect non-zero digit values and their original indices in s
        nz_vals: List[int] = []
        nz_pos: List[int] = []
        for idx, ch in enumerate(s):
            val = ord(ch) - 48
            if val != 0:
                nz_vals.append(val)
                nz_pos.append(idx)

        k = len(nz_vals)

        # Precompute powers of 10 up to k
        pow10 = [1] * (k + 1)
        for i in range(1, k + 1):
            pow10[i] = (pow10[i - 1] * 10) % MOD

        # Left-to-right prefix concatenation values and digit sums over non-zero digits
        pref_val = [0] * (k + 1)
        pref_sum = [0] * (k + 1)
        for j, val in enumerate(nz_vals):
            pref_val[j + 1] = (pref_val[j] * 10 + val) % MOD
            pref_sum[j + 1] = pref_sum[j] + val

        # first_nz[i]: smallest non-zero digit index >= i (or k if none)
        first_nz = [k] * (m + 1)
        ptr = k - 1
        for i in range(m - 1, -1, -1):
            first_nz[i] = first_nz[i + 1]
            if ptr >= 0 and nz_pos[ptr] == i:
                first_nz[i] = ptr
                ptr -= 1

        # last_nz[i]: largest non-zero digit index <= i (or -1 if none)
        last_nz = [-1] * m
        ptr = 0
        for i in range(m):
            if i > 0:
                last_nz[i] = last_nz[i - 1]
            if ptr < k and nz_pos[ptr] == i:
                last_nz[i] = ptr
                ptr += 1

        ans: List[int] = []
        for l, r in queries:
            a = first_nz[l]
            b = last_nz[r]
            if a > b:
                ans.append(0)
                continue

            length = b - a + 1
            x = (pref_val[b + 1] - pref_val[a] * pow10[length]) % MOD
            digit_sum = pref_sum[b + 1] - pref_sum[a]
            ans.append((x * digit_sum) % MOD)

        return ans