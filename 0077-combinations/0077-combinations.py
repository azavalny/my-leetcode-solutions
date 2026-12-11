class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        """
        return all possible combinations of k numbers from 1 to n
        no duplicates within each list

        """
        sol = []

        def dfs(cur_array, i):
            if len(cur_array) > k:
                return
            if len(cur_array) == k:
                sol.append(cur_array.copy())
                return

            if i > n:
                return

            cur_array.append(i)
            dfs(cur_array, i+1)
            cur_array.pop()
            dfs(cur_array, i+1)


        dfs([], 1)
        return sol
            