class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        """
        return power set of integers that might have duplicates
        solution must not have duplicates
        """
        sol = set()
        
        def dfs(i, cur_array):
            if i == len(nums):
                sorted_arr = list(sorted(cur_array.copy()))
                sorted_str = ",".join([str(i) for i in sorted_arr])
                sol.add(sorted_str)
                return

            cur_array.append(nums[i])
            dfs(i+1, cur_array)
            cur_array.pop()
            dfs(i+1, cur_array)

        dfs(0, [])
        res = []
        for value in sol:
            cur_list = []
            value_arr = value.split(",")
            print(value_arr)
            for c in value_arr:
                if c.isdigit() or (len(c) > 1 and c[0] == "-"):
                    cur_list.append(int(c))
            res.append(cur_list)
        return res