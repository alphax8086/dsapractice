class Solution1:
    def minLights(self, lights: list[int]) -> int:
        N = len(lights)

        # diff[i] tells how the number of bulbs lighting a position changes at i
        diff = [0] * (N + 1)

        for i in range(N):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(N - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        count = 0
        lit = 0
        # the road is lit up to (not including) this position by the bulbs we added
        coveredUntil = 0

        for i in range(N):
            lit += diff[i]

            # a dark position that no added bulb reaches : place a bulb right after it,
            # that lights i, i + 1 and i + 2 which reaches as far to the right as possible
            if lit == 0 and i >= coveredUntil:
                count += 1
                coveredUntil = i + 3

        return count

        # Complexity analysis
        # Time : O(N)
        # Space : O(N)


def p1():
    # Problem 1 : POTD Leetcode 3964. Minimum Lights to Illuminate a Road - https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/?envType=daily-question&envId=2026-12-28

    testcase = [
        [[0, 0, 0, 0], 2],
        [[0, 0, 0, 2, 0], 1],
        [[0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1], 3],
        [[1], 0],
        [[0], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.minLights(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def subarrayRanges(self, arr: list[int]) -> int:
        N = len(arr)

        # sum of ranges = (sum of the maximum of every subarray) - (sum of the minimum of every subarray)
        # the sum of minimums of arr is the negative of the sum of maximums of the negated arr
        # so the answer is the sum of maximums of arr + the sum of maximums of the negated arr
        total = 0

        for sign in [1, -1]:
            # stack holds indexes whose values go from big to small
            stack = []

            # endingHere[i] = sum of the maximum of every subarray that ends at i
            endingHere = [0] * N

            for i in range(N):
                value = sign * arr[i]

                while stack and sign * arr[stack[-1]] <= value:
                    stack.pop()

                if stack:
                    previous = stack[-1]
                    # subarrays starting after previous have value as maximum, the others reuse previous
                    endingHere[i] = endingHere[previous] + value * (i - previous)
                else:
                    # value is the maximum of every subarray that ends at i
                    endingHere[i] = value * (i + 1)

                stack.append(i)
                total += endingHere[i]

        return total

        # Complexity analysis
        # Time : O(N) as every index is pushed and popped at most once
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Sum of Subarray Ranges - https://www.geeksforgeeks.org/problems/sum-of-subarray-ranges--102202/1

    testcase = [
        [[1, 2, 3], 4],
        [[1, 3, 3], 4],
        [[4, -2, -3, 4, 1], 59],
        [[4], 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.subarrayRanges(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 28 of December 2026

    p1()

    p2()
