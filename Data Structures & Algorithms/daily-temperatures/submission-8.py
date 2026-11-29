class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        idx_stack = []
        res = [0] * len(temperatures)
        for idx, temp in enumerate(temperatures):
            while idx_stack and temperatures[idx_stack[-1]] < temp:
                old_idx = idx_stack.pop()
                res[old_idx] = idx - old_idx
            idx_stack.append(idx)
        return res