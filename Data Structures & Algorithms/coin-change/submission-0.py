class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = [amount + 1] * (amount+1)
        dp[0] = 0
        # [0, 25, 25, 25]
        # [0, 25, 1, 25]
        # [2, 4, 5, 6, 8]
        # find out how many coins are needed to make each value
        for a in range(1, amount+1):
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - c])
            
        return dp[amount] if dp[amount] != amount + 1 else -1

