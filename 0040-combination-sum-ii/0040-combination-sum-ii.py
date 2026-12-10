class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        """
        each number in candidates may only be used once in combination

        find all unique combinations in candiates where candidate nums sum to target

        sort candidates
        sol = []
        recurse(current array, current sum, current index):
            if we went over limit return
            if we reached limit add to sol

            if we've skipped current keep skipping
            try with current and without
        """
        sol = []

        def dfs(i, cur_sum, cur_array, skipped):
            if cur_sum == target:
                sol.append(cur_array.copy())
                return 
                
            if i == len(candidates):
                return
            if cur_sum > target:
                return

            if candidates[i] in skipped:
                dfs(i + 1, cur_sum, cur_array, skipped)
                return
            
            cur_sum += candidates[i]
            cur_array.append(candidates[i])
            dfs(i+1, cur_sum, cur_array, skipped)

            cur_sum -= candidates[i]
            cur_array.pop()
            skipped.add(candidates[i])
            dfs(i+1, cur_sum, cur_array, skipped)
            skipped.remove(candidates[i])

        dfs(0, 0, [], set())
        return sol