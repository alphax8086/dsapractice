class Solution1:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        # before[v] = mask of the nodes that must come before v
        before = [0] * n

        for u, v in edges:
            before[v] |= 1 << u

        full = (1 << n) - 1

        # ones[mask] = how many nodes are in mask
        ones = [0] * (1 << n)

        for mask in range(1, 1 << n):
            ones[mask] = ones[mask >> 1] + (mask & 1)

        # dp[mask] = best profit when the nodes in mask took the first ones[mask] positions, -1 if impossible
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(full):
            if dp[mask] < 0:
                continue

            # the next node gets this position
            position = ones[mask] + 1

            # go through the nodes that are not placed yet
            notPlaced = full ^ mask

            while notPlaced:
                lowest = notPlaced & -notPlaced
                notPlaced ^= lowest
                v = lowest.bit_length() - 1

                # v can go next only when everything it depends on is already placed
                if before[v] & mask == before[v]:
                    profit = dp[mask] + score[v] * position

                    if profit > dp[mask | lowest]:
                        dp[mask | lowest] = profit

        return dp[full]

        # Complexity analysis
        # Time : O(N * 2^N)
        # Space : O(2^N)


def p1():
    # Problem 1 : POTD Leetcode 3530. Maximum Profit from Valid Topological Order in DAG - https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/description/?envType=daily-question&envId=2026-12-29

    testcase = [
        [2, [[0, 1]], [2, 3], 8],
        [3, [[0, 1], [0, 2]], [1, 6, 3], 25],
        [3, [[0, 1], [1, 2]], [5, 3, 8], 35],
        [3, [], [2, 1, 3], 14],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.maxProfit(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def minSubsets(self, arr: list[int]) -> int:
        # code here
        # IDEA: find frequency of all elements
        # return the max(frequency)
        # as we can create subset as large as possible,
        # so we will put all unique elements into one subset
        # so we will end up with max frequency number of subsets

        count = {}

        for value in arr:
            if value in count:
                count[value] += 1
            else:
                count[value] = 1

        best = 0

        for value in count:
            best = max(best, count[value])

        return best

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Minimum Subsets with Distinct - https://www.geeksforgeeks.org/problems/minimum-subsets-with-distinct-elements/1

    testcase = [
        [[1, 2, 3, 4], 1],
        [[1, 2, 3, 3], 2],
        [[5, 5, 5, 1, 1], 3],
        [[7], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.minSubsets(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 29 of December 2026

    p1()

    p2()
