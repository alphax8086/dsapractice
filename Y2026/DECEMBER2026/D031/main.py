class Solution1:
    def findCenter(self, edges: list[list[int]]) -> int:
        # the center is on every edge, so it is the node the first two edges share
        a, b = edges[0]
        c, d = edges[1]

        if a == c or a == d:
            return a

        return b

        # Complexity analysis
        # Time : O(1)
        # Space : O(1)


def p1():
    # Problem 1 : POTD Leetcode 1791. Find Center of Star Graph - https://leetcode.com/problems/find-center-of-star-graph/description/?envType=daily-question&envId=2026-12-31

    testcase = [
        [[[1, 2], [2, 3], [4, 2]], 2],
        [[[1, 2], [5, 1], [1, 3], [1, 4]], 1],
        [[[3, 1], [2, 3]], 3],
        [[[1, 2], [1, 3]], 1],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s1 = Solution1()
        result = s1.findCenter(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P1): result={result}")


class Solution2:
    def rotation(self, n: int) -> list[int]:
        # run the process on the positions 0..n-1 of the deck instead of on card numbers
        # the position removed in round k is the position that must hold card k
        # moving cards from the front to the back never changes the circular order of the deck,
        # so the deck is always the remaining positions in circle, starting at the front
        # we only need the rank of the front among the remaining positions, and a way to find
        # the position with a given rank : a Fenwick tree that stores 1 for every remaining position

        tree = [0] * (n + 1)

        for i in range(1, n + 1):
            tree[i] += 1
            parent = i + (i & -i)
            if parent <= n:
                tree[parent] += tree[i]

        # biggest power of two that is at most n, used to search the tree
        top = 1
        while top * 2 <= n:
            top *= 2

        arrangement = [0] * n
        # rank of the front among the remaining positions (0 based)
        front = 0

        for k in range(1, n + 1):
            remaining = n - k + 1

            # moving k cards to the back, the card at this rank is the one removed
            rank = (front + k) % remaining

            # find the position whose rank is "rank" : the (rank + 1)-th remaining position
            need = rank + 1
            index = 0
            step = top

            while step > 0:
                if index + step <= n and tree[index + step] < need:
                    index += step
                    need -= tree[index]
                step //= 2

            # index + 1 is the Fenwick index, so the position is index
            arrangement[index] = k

            # take it out of the tree
            i = index + 1
            while i <= n:
                tree[i] -= 1
                i += i & -i

            # the new front is the card after the removed one, it now has the removed card's rank
            if remaining > 1:
                front = rank % (remaining - 1)

        return arrangement

        # Complexity analysis
        # Time : O(N log N)
        # Space : O(N)


def p2():
    # Problem 2 : POTD Geeksforgeeks Initial Arrangement of Cards - https://www.geeksforgeeks.org/problems/card-rotation5834/1

    testcase = [
        [1, [1]],
        [2, [2, 1]],
        [3, [3, 1, 2]],
        [4, [2, 1, 4, 3]],
        [5, [3, 1, 4, 5, 2]],
        [7, [5, 1, 3, 4, 2, 6, 7]],
    ]

    for line in testcase:
        [*inputs, expected] = line
        s2 = Solution2()
        result = s2.rotation(*inputs)
        assert result == expected, f"Test failed: expected {expected}, got {result}"
        print(f"Testcase passed (P2): result={result}")


if __name__ == "__main__":
    # Day 31 of December 2026

    p1()

    p2()
