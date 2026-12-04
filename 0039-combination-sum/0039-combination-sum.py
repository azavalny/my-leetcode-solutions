class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        """
        distinct candiates, return unique combinations of candiates that sum to target
        same number can be chosen unlimited number of times

        candidates = [2,3,6,7], target = 7

        candidates = [2,3,5], target = 6
        [2, 2, 2], [3, 3]


        backtrack and prune if sum becomes larger than target
        branching factor?
        """ 
        sol = []
        def dfs(cur, cur_sum, cur_index):
            if cur_sum > target:
                return
            if cur_sum == target:
                sol.append(cur.copy())
                return
            for i in range(cur_index, len(candidates)):
                cur.append(candidates[i])
                cur_sum += candidates[i]
                dfs(cur, cur_sum, i)
                cur.pop()
                cur_sum -= candidates[i]
            
        dfs([], 0, 0)
        return sol