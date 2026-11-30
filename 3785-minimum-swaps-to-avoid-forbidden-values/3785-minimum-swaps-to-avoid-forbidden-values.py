class Solution(object):
    def minSwaps(self, a, f):
        cnt = 0
        n = len(a)
        maxi = 0
        a_map = Counter()
        f_map = Counter()
        matching = Counter()

        for i in range(n):
            if a[i] == f[i]:
                cnt += 1
                matching[a[i]] += 1
                maxi = max(maxi, matching[a[i]])
            a_map[a[i]] += 1
            f_map[f[i]] += 1

        for key, val in a_map.items():
            if val > n - f_map.get(key, 0):
                return -1

        return max(maxi, (cnt + 1)//2)