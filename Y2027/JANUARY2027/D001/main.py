# isBadVersion is given by LeetCode, this copy only exists so the tests below can run here
badVersion = 0


def isBadVersion(version: int) -> bool:
    return version >= badVersion


class Solution1:
    def firstBadVersion(self, n: int) -> int:
        # versions before the first bad one are good and all versions from it on are bad,
        # so binary search for the first version that is bad
        left = 1
        right = n

        while left < right:
            mid = left + (right - left) // 2

            if isBadVersion(mid):
                # mid might be the first bad version, so keep it
                right = mid
            else:
                left = mid + 1

        return left

        # Complexity analysis
        # Time : O(log N) calls to isBadVersion
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 278. First Bad Version - https://leetcode.com/problems/first-bad-version/description/?envType=daily-question&envId=2027-01-01

    testcase = [
        [5, 4, 4],
        [1, 1, 1],
        [3, 3, 3],
        [10, 1, 1],
        [2147483647, 2147483647, 2147483647],
        [2147483647, 1, 1],
        [2147483647, 1073741825, 1073741825],
    ]

    global badVersion

    for line in testcase:
        [n, bad, expected] = line
        badVersion = bad
        s1 = Solution1()
        result = s1.firstBadVersion(n)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def minDecreasingSub(self, arr: list[int]) -> int:
        # tails holds the last element of every subsequence built so far, in increasing order
        tails = []

        for x in arr:
            # x can go after any subsequence that ends with a bigger value
            # use the one with the smallest such end, so the bigger ends stay available for later
            left = 0
            right = len(tails)

            while left < right:
                mid = (left + right) // 2

                if tails[mid] > x:
                    right = mid
                else:
                    left = mid + 1

            if left == len(tails):
                # no subsequence ends with something bigger, start a new one
                tails.append(x)
            else:
                tails[left] = x

        return len(tails)

        # Complexity analysis
        # Time : O(N log N)
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Split into Sorted Subsequences - https://www.geeksforgeeks.org/problems/split-into-subsequences/1

    testcase = [
        [[3, 5, 1, 2], 2],
        [[3, 3, 3], 3],
        [[5, 4, 3, 2, 1], 1],
        [[1, 2, 3, 4], 4],
        [[7], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.minDecreasingSub(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 1 of January 2027

    p1()

    p2()
