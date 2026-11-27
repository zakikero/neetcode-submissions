class Solution:
    def climbStairs(self, n: int) -> int:
        
        def climbMemo(n: int, cache) -> int: 

            if n <= 2:
                return n

            if n in cache:
                return cache[n]

            cache[n] = climbMemo(n-1, cache) + climbMemo(n-2, cache)

            return cache[n]
            

        return climbMemo(n, {})


