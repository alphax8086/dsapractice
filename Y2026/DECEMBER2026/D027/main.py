class Solution1:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"

        if timer == 30:
            return "Orange"

        if 30 < timer <= 90:
            return "Red"

        return "Invalid"

        # Complexity analysis
        # Time : O(1)
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 3894. Traffic Signal Color - https://leetcode.com/problems/traffic-signal-color/description/?envType=daily-question&envId=2026-12-27

    testcase = [
        [60, "Red"],
        [5, "Invalid"],
        [0, "Green"],
        [30, "Orange"],
        [90, "Red"],
        [91, "Invalid"],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.trafficSignal(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        # the longest bitonic sequence over [l, r] uses every value on the way up (except r)
        # and every value on the way down (including r) : 2 * (r - l) + 1 numbers
        if n > 2 * (r - l) + 1:
            return [-1]

        # start with r - 1 so the sequence begins as large as possible and still has room to go up to r
        result = [r - 1]

        # then the peak r and the way down : r, r - 1, ..., l
        value = r
        while len(result) < n and value >= l:
            result.append(value)
            value -= 1

        # if still short, put smaller numbers in front : r - 2, r - 3, ..., l
        value = r - 2
        while len(result) < n and value >= l:
            result.insert(0, value)
            value -= 1

        return result

        # Complexity analysis
        # Time : O(N^2) in the worst case because of insert at the front, fine for small N
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Lexicographically Largest Bitonic Sequence - https://www.geeksforgeeks.org/problems/lexicographically-largest-bitonic-sequence--104046/1

    testcase = [
        [5, 3, 10, [9, 10, 9, 8, 7]],
        [7, 2, 5, [2, 3, 4, 5, 4, 3, 2]],
        [3, 4, 5, [4, 5, 4]],
        [4, 4, 5, [-1]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.bitonicArray(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 27 of December 2026

    p1()

    p2()
