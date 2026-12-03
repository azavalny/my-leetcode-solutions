class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        """
        return power set w/ no duplicates
        O(n2^n) n*(include/not include)^2

        [1, 2, 3] 
        = [], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1,2,3]

        each level of the tree you're iterating through the array


                        null
                1               []
             2   []            2       []
         3    []        3      []   3    []
    [1,2,3] [1,2] [1,3] [1]  [2, 3] [2] [3] [ ]
        """
        sol = []
        curr_array = []
        def dfs(i):
            if i == len(nums):
                sol.append(curr_array.copy()) # deep copy of array
                return

            curr_array.append(nums[i])
            dfs(i+1)
            curr_array.pop()
            dfs(i+1)

        dfs(0)
        return sol
            