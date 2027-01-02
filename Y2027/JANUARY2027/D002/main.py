class Solution1:
    def secondHighest(self, s: str) -> int:
        # collect the different digits that appear in s
        digits = set()

        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))

        if len(digits) < 2:
            return -1

        return sorted(digits)[-2]

        # Complexity analysis
        # Time : O(N) as there are at most 10 different digits to sort
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 1796. Second Largest Digit in a String - https://leetcode.com/problems/second-largest-digit-in-a-string/description/?envType=daily-question&envId=2027-01-02

    testcase = [
        ["dfa12321afd", 2],
        ["abc1111", -1],
        ["a", -1],
        ["ab5c3", 3],
        ["9x9y0", 0],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.secondHighest(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def countSubarrays(self, arr: list[int], l: int, r: int) -> int:
        # subarrays whose maximum is in [l, r]
        # = subarrays whose maximum is at most r - subarrays whose maximum is at most l - 1
        def countAtMost(limit: int) -> int:
            total = 0

            # how many elements in a row, ending at the current one, are all at most limit
            run = 0

            for value in arr:
                if value <= limit:
                    run += 1
                else:
                    run = 0

                # every subarray that ends here and stays inside the run has a maximum <= limit
                total += run

            return total

        return countAtMost(r) - countAtMost(l - 1)

        # Complexity analysis
        # Time : O(N)
        # Space : O(1)


def p2():
    # Problem 2 : POTD Geeksforgeeks Subarrays with Max in Range - https://www.geeksforgeeks.org/problems/number-of-subarrays-with-maximum-values-in-given-range5949/1

    testcase = [
        [[1, 2, 3, 4, 5], 2, 5, 14],
        [[3, 1, 6, 4], 3, 6, 9],
        [[1, 2, 3, 4], 5, 7, 0],
        [[2, 0, 11, 3, 0], 1, 10, 4],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.countSubarrays(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 2 of January 2027

    p1()

    p2()
