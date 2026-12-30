class Solution1:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}

        for word in arr:
            if word in count:
                count[word] += 1
            else:
                count[word] = 1

        # go through the array in order and count the strings that appear only once
        for word in arr:
            if count[word] == 1:
                k -= 1

                if k == 0:
                    return word

        return ""

        # Complexity analysis
        # Time : O(N) as each string has at most 5 letters
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 2053. Kth Distinct String in an Array - https://leetcode.com/problems/kth-distinct-string-in-an-array/description/?envType=daily-question&envId=2026-12-30

    testcase = [
        [["d", "b", "c", "b", "c", "a"], 2, "a"],
        [["aaa", "aa", "a"], 1, "aaa"],
        [["a", "b", "a"], 3, ""],
        [["x", "x"], 1, ""],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.kthDistinct(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result!r}")


class Solution2:
    def minTime(self, times: list[int]) -> int:
        # slowest people are handled two at a time, so work on a sorted copy
        t = sorted(times)
        N = len(t)
        total = 0

        # while 4 or more people are left, take the two slowest across
        while N > 3:
            # plan A : the fastest goes with each of the two slowest in turn
            #          (fastest + slowest over, fastest back, fastest + second slowest over, fastest back)
            planA = 2 * t[0] + t[N - 2] + t[N - 1]

            # plan B : the two fastest escort, the two slowest cross together
            #          (two fastest over, fastest back, two slowest over, second fastest back)
            planB = t[0] + 2 * t[1] + t[N - 1]

            total += min(planA, planB)
            N -= 2

        if N == 3:
            total += t[0] + t[1] + t[2]
        elif N == 2:
            total += t[1]
        elif N == 1:
            total += t[0]

        return total

        # Complexity analysis
        # Time : O(N log N) for the sort
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Bridge and Torch - https://www.geeksforgeeks.org/problems/bridge-and-torch-problem/1

    testcase = [
        [[1, 2, 5, 8], 15],
        [[1, 2, 5, 10], 17],
        [[1, 2, 3], 6],
        [[3, 7], 7],
        [[5], 5],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.minTime(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 30 of December 2026

    p1()

    p2()
