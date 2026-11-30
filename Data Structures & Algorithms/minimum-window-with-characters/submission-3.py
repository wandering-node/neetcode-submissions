class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count = collections.Counter(t)
        need = len(count.keys())
        have = 0
        l = 0
        sub_count = {}
        res = ""
        res_start = 0
        res_len = float("inf")
        for r, char in enumerate(s):
            if char in count:
                sub_count[char] = sub_count.get(char, 0) + 1
                if sub_count[char] == count[char]:
                    have += 1
                while need == have:
                    if r - l + 1 < res_len:
                        res_len = r - l + 1
                        res_start = l
                    if s[l] in count:
                        sub_count[s[l]] -= 1
                        if sub_count[s[l]] < count[s[l]]:
                            have -= 1
                    l += 1
        return "" if res_len == float("inf") else s[res_start:res_start + res_len]
