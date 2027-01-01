class Solution(object):
    def prefixConnected(self, words, k):
        words.sort()
        n = len(words)
        ans = 0
        i = 0
        while i < n:
            if len(words[i]) < k: 
                i += 1
                continue
            pre = words[i][:k]
            j = i+1
            while j < n and words[j][:k] == pre: j+= 1
            if j - i > 1: ans += 1
            i = j
        return ans