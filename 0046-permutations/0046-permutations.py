class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        """
        [1,2,3]
        i

        for each i in list:
            dfs of permutation of it and everything else (with list elements swapped until you get to end of list)

        nums = [1,2,3]
        Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

        O(n*n!)
        """
        visited = set()
        sol = []
        
        def dfs(visited, cur_array):
            if len(visited) == len(nums):
                sol.append(cur_array.copy())
            for i in range(len(nums)):
                if nums[i] in visited:
                    continue
                visited.add(nums[i])
                cur_array.append(nums[i])
                dfs(visited, cur_array)
                visited.remove(nums[i])
                cur_array.pop()
        dfs(set(), [])
        return sol