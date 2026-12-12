class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()  # Change 1: group duplicates together
        result = []

        def solve(index, total, subset):
            if total == target:
                result.append(subset.copy())
                return  # Bug fix: stop once we find a valid combination
            if total > target or index >= len(candidates):
                return

            # Pick (P)
            subset.append(candidates[index])
            solve(index + 1, total + candidates[index], subset)
            subset.pop()

            # Change 2: Skip all duplicate values before Not Pick (NP)
            while index + 1 < len(candidates) and candidates[index] == candidates[index + 1]:
                index += 1

            # Not Pick (NP)
            solve(index + 1, total, subset)

        solve(0, 0, [])
        return result