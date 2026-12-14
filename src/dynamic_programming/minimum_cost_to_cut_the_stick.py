"""DP 50. Minimum Cost to Cut the Stick

Problem Statement:
    A stick of length n runs from position 0 to position n. Make a cut
    at every position in cuts. You may choose the order of the cuts.
    Each cut splits the piece containing that position in two and costs
    the length of that piece just before the cut. Return the smallest
    possible sum of the costs of all cuts.

Constraints (takeUforward practice version):
    2 <= n <= 100_000
    1 <= len(cuts) <= min(n - 1, 100)
    1 <= cuts[i] <= n - 1
    All cut positions are distinct.

Original Examples:
    1. Input: n = 7, cuts = [1, 3, 4, 5]
       Output: 16
       Cutting at 3, 5, 1, then 4 costs 7 + 4 + 3 + 2.

    2. Input: n = 7, cuts = [1, 3, 6]
       Output: 14
       Cut at 3 first, then cut the two remaining pieces at 1 and 6.
       The costs are 7 + 3 + 4.

Added Practice Examples:
    1. Input: n = 2, cuts = [1]
       Output: 2
       The only cut costs the length of the original stick.

    2. Input: n = 10, cuts = [1, 9]
       Output: 19
       Either first cut costs 10 and leaves a length-9 piece to cut.

    3. Input: n = 10, cuts = [8, 2, 5]
       Output: 20
       Cut at 5 first. The cuts at 2 and 8 then cost 5 each.

Sources:
    https://www.youtube.com/watch?v=xwomavsC86c
    https://takeuforward.org/practice/dsa/minimum-cost-to-cut-the-stick
"""


def minimum_cost_to_cut_the_stick_recursion(n: int, cuts: list[int]) -> int:
    """Return the minimum total cost of making all required cuts.

    Args:
        n: The length of the stick.
        cuts: Distinct positions strictly between 0 and n, in any order.

    Returns:
        The smallest total cost, charging the current piece's length
        for each cut.

    Approach:
        Exhaustive recursion over the possible first cuts.

        1. Build a new sorted list with the stick's ends, 0 and n,
           around the required cuts. The caller's list keeps its order.
           Start with all the real cuts, at indices 1 through size.
        2. In each call, start_index and end_index are the first and
           last pending cut indices, inclusive. Return zero when
           start_index > end_index. Equal indices mean one cut remains.
        3. Read the piece's boundaries just outside the pending cuts.
           Subtract the left boundary from the right boundary once,
           since every possible first cut starts with that same piece.
        4. Try each pending cut as the first one. Add the piece length
           and the cheapest costs for the cuts to its left and right.
           For a stick of length 10 with cuts at 2, 5, and 8, trying 5
           first costs 10 and leaves two length-5 pieces, each with one
           cut. That trial costs 10 + 5 + 5 = 20.
        5. Keep the lowest total across the trials and return it as an
           integer. Every nonempty range tries at least one cut, so a
           finite cost replaces the initial infinity.

    Time Complexity:
        O(3^c), where c is the number of cuts. The recursion tries every
        first cut and recomputes smaller ranges. This takes too long
        near the 100-cut limit.

    Space Complexity:
        O(c) auxiliary space, excluding the input. The sorted list
        and the deepest chain of recursive calls both grow with c.
    """
    # 1. Put the stick's ends around the sorted cut positions.
    size: int = len(cuts)
    cuts = [0] + sorted(cuts) + [n]

    def cut_stick(start_index: int, end_index: int) -> int:
        # 2. An empty range of pending cuts costs zero.
        if start_index > end_index:
            return 0

        min_cost: float | int = float("inf")
        # 3. Measure the piece once using the two outer boundaries.
        current_rod_length: int = cuts[end_index + 1] - cuts[start_index - 1]
        # 4. Try each first cut and finish both resulting pieces.
        for middle_index in range(start_index, end_index + 1):
            current_cost: int = (
                current_rod_length
                + cut_stick(start_index=start_index, end_index=middle_index - 1)
                + cut_stick(start_index=middle_index + 1, end_index=end_index)
            )
            # 5. Track the cheapest total for this piece.
            min_cost = min(min_cost, current_cost)
        return int(min_cost)

    # 1. Begin with all required cuts between the two ends.
    return cut_stick(start_index=1, end_index=size)


def minimum_cost_to_cut_the_stick_memoization(n: int, cuts: list[int]) -> int:
    """Return the minimum total cost of making all required cuts.

    Args:
        n: The length of the stick.
        cuts: Distinct positions strictly between 0 and n, in any order.

    Returns:
        The smallest total cost when each cut costs the length of the
        piece being cut.

    Approach:
        Top-down dynamic programming (memoization).

        1. Make a sorted copy of the cut positions and add the stick's
           ends, 0 and n. The caller's list keeps its original order.
           Set up a cache for each range of pending cuts. None means
           its minimum cost has yet to be computed.
        2. Treat start_index and end_index as the first and last pending
           cut indices, inclusive. Return zero when the first is past
           the last. Equal indices mean one cut remains. If the range
           has a cached cost, return it.
        3. Measure the piece using the positions just outside the
           pending range. Try every pending cut as the first cut on
           that same piece. Add its length to the cheapest costs for
           the cuts on either side. For a length-10 stick with cuts at
           2, 5, and 8, trying 5 first costs 10 + 5 + 5 = 20.
        4. After comparing every first cut, store the smallest total
           as an integer. Later calls for the same range reuse it.
        5. Start with all real cuts, at indices 1 through size.

    Time Complexity:
        O(c^3), where c is the number of required cuts. There are
        O(c^2) ranges, and each checks up to c first cuts once.

    Space Complexity:
        O(c^2) auxiliary space, excluding the input. The cache uses
        quadratic space, and the sorted copy and stack use O(c) space.
    """
    # 1. Prepare the cache and the sorted positions with both ends.
    size: int = len(cuts)

    min_cost_dp: list[list[int | None]] = [[None] * (size + 1) for _ in range(size + 1)]
    cuts = [0] + sorted(cuts) + [n]

    def cut_stick(start_index: int, end_index: int) -> int:
        # 2. Handle an empty range or reuse its saved cost.
        if start_index > end_index:
            return 0

        if min_cost_dp[start_index][end_index] is not None:
            return min_cost_dp[start_index][end_index]

        min_cost: int | float = float("inf")

        # 3. Measure the piece and compare all possible first cuts.
        current_rod_length: int = cuts[end_index + 1] - cuts[start_index - 1]
        for middle_index in range(start_index, end_index + 1):
            current_cost: int = (
                current_rod_length
                + cut_stick(start_index=start_index, end_index=middle_index - 1)
                + cut_stick(start_index=middle_index + 1, end_index=end_index)
            )
            min_cost = min(min_cost, current_cost)
        # 4. Cache the minimum after all candidates have been checked.
        min_cost_dp[start_index][end_index] = int(min_cost)
        return min_cost_dp[start_index][end_index]

    # 5. Begin with every required cut pending.
    return cut_stick(start_index=1, end_index=size)


def minimum_cost_to_cut_the_stick_tabulation(n: int, cuts: list[int]) -> int:
    """Return the minimum total cost of making all required cuts.

    Args:
        n: The length of the stick.
        cuts: Distinct positions strictly between 0 and n, in any order.

    Returns:
        The smallest total cost when each cut costs the length of the
        piece being cut.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Sort a copy of the cuts and add the stick's ends, 0 and n.
           This preserves the caller's list order. Each table entry
           stores the cheapest cost to make the cuts from start_index
           through end_index, including both. Empty ranges have cost
           zero. The extra row at size + 1 lets the last cut read an
           empty right range.
        2. Move start_index backward so right ranges are ready first.
           For each start, move end_index forward from start_index so
           smaller left ranges on the same row are ready too. Equal
           indices mean there is exactly one cut to make.
        3. Find the ends of the current piece just outside the pending
           cuts. Its length is cuts[end_index + 1] - cuts[start_index - 1].
           Try every pending cut as the first cut on that same piece.
           Add the piece's length and the saved costs of both sides.
        4. Save the cheapest total for the current piece.
        5. Return the cost for all required cuts, from index 1 to size.

        Walkthrough for n = 7 and required cuts [1, 3, 4, 5].
        Each diagram shows the two ends and the pending cuts between them.
        The first number in each cost is the piece length. An empty side
        adds zero. Here dp is short for min_cost_dp.

        Index:      0   1   2   3   4   5
        Position:   0   1   3   4   5   7

        1. dp[4][4], start_index = 4
           Index:       3 ────── 4 ────── 5
           Position:    4        5        7
                     left end   cut    right end
           Cut at 5 → 7 - 4 = 3. Save 3.
                             ↓
        2. dp[3][3], start_index = 3
           Index:       2 ────── 3 ────── 4
           Position:    3        4        5
                     left end   cut    right end
           Cut at 4 → 5 - 3 = 2. Save 2.
                             ↓
        3. dp[3][4]
           Index:       2 ────── 3 ────── 4 ────── 5
           Position:    3        4        5        7
                     left end   cut      cut    right end
           Cut at 4 first → 4 + dp[4][4] = 7.
           Cut at 5 first → 4 + dp[3][3] = 6. Save 6.
                             ↓
        4. dp[2][2], start_index = 2
           Index:       1 ────── 2 ────── 3
           Position:    1        3        4
                     left end   cut    right end
           Cut at 3 → 4 - 1 = 3. Save 3.
                             ↓
        5. dp[2][3]
           Index:       1 ────── 2 ────── 3 ────── 4
           Position:    1        3        4        5
                     left end   cut      cut    right end
           Cut at 3 first → 4 + dp[3][3] = 6.
           Cut at 4 first → 4 + dp[2][2] = 7. Save 6.
                             ↓
        6. dp[2][4]
           Index:       1 ────── 2 ────── 3 ────── 4 ────── 5
           Position:    1        3        4        5        7
                     left end   cut      cut      cut    right end
           Cut at 3 first → 6 + dp[3][4] = 12.
           Cut at 4 first → 6 + dp[2][2] + dp[4][4] = 12.
           Cut at 5 first → 6 + dp[2][3] = 12. Save 12.
                             ↓
        7. dp[1][1], start_index = 1
           Index:       0 ────── 1 ────── 2
           Position:    0        1        3
                     left end   cut    right end
           Cut at 1 → 3 - 0 = 3. Save 3.
                             ↓
        8. dp[1][2]
           Index:       0 ────── 1 ────── 2 ────── 3
           Position:    0        1        3        4
                     left end   cut      cut    right end
           Cut at 1 first → 4 + dp[2][2] = 7.
           Cut at 3 first → 4 + dp[1][1] = 7. Save 7.
                             ↓
        9. dp[1][3]
           Index:       0 ────── 1 ────── 2 ────── 3 ────── 4
           Position:    0        1        3        4        5
                     left end   cut      cut      cut    right end
           Cut at 1 first → 5 + dp[2][3] = 11.
           Cut at 3 first → 5 + dp[1][1] + dp[3][3] = 10.
           Cut at 4 first → 5 + dp[1][2] = 12. Save 10.
                             ↓
        10. dp[1][4], the whole stick
            Index:      0 ────── 1 ────── 2 ────── 3 ────── 4 ────── 5
            Position:   0        1        3        4        5        7
                     left end   cut      cut      cut      cut    right end
            Cut at 1 first → 7 + dp[2][4] = 19.
            Cut at 3 first → 7 + dp[1][1] + dp[3][4] = 16.
            Cut at 4 first → 7 + dp[1][2] + dp[4][4] = 17.
            Cut at 5 first → 7 + dp[1][3] = 17. Save 16.

    Time Complexity:
        O(c^3), where c is the number of cuts. There are O(c^2)
        ranges, and each tries up to c first cuts.

    Space Complexity:
        O(c^2) auxiliary space, excluding the input. The table uses
        quadratic space, and the sorted positions use O(c) space.
    """
    # 1. Add both boundaries and initialize empty ranges to zero.
    size: int = len(cuts)
    cuts = [0] + sorted(cuts) + [n]
    min_cost_dp: list[list[int]] = [[0] * (size + 2) for _ in range(size + 2)]

    # 2. Fill later rows first and earlier columns first within each row.
    for start_index in range(size, 0, -1):
        for end_index in range(start_index, size + 1):
            min_cost: int | float = float("inf")
            # 3. Measure the piece and try every first cut.
            current_rod_length: int = cuts[end_index + 1] - cuts[start_index - 1]
            for middle_index in range(start_index, end_index + 1):
                current_cost: int = (
                    current_rod_length
                    + min_cost_dp[start_index][middle_index - 1]
                    + min_cost_dp[middle_index + 1][end_index]
                )
                min_cost = min(min_cost, current_cost)
            # 4. Save the cheapest total for this piece.
            min_cost_dp[start_index][end_index] = int(min_cost)

    # 5. Read the cost of making all required cuts.
    return min_cost_dp[1][size]


def solve() -> None:
    n = 7
    cuts = [1, 3, 4, 5]
    expected = 16
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The smallest stick has one required cut.
    n = 2
    cuts = [1]
    expected = 2
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A cut near the left end of the longest stick.
    n = 100_000
    cuts = [1]
    expected = 100_000
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A cut near the right end of the longest stick.
    n = 100_000
    cuts = [99_999]
    expected = 100_000
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Either first cut gives the same total.
    n = 10
    cuts = [1, 9]
    expected = 19
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is the leftmost required cut.
    n = 10
    cuts = [6, 9]
    expected = 14
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is the rightmost required cut.
    n = 10
    cuts = [1, 4]
    expected = 14
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut in the middle first even when the input is unsorted.
    n = 10
    cuts = [8, 2, 5]
    expected = 20
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the second original example.
    n = 7
    cuts = [1, 3, 6]
    expected = 14
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut at every interior position on a short stick.
    n = 8
    cuts = list(range(1, 8))
    expected = 24
    result = minimum_cost_to_cut_the_stick_recursion(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Compare orders for the four required cuts in the original example.
    n = 7
    cuts = [1, 3, 4, 5]
    expected = 16
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The smallest stick has one required cut.
    n = 2
    cuts = [1]
    expected = 2
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut at the smallest position on the longest stick.
    n = 100_000
    cuts = [1]
    expected = 100_000
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut at the largest position on the longest stick.
    n = 100_000
    cuts = [99_999]
    expected = 100_000
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Either first cut gives the same total.
    n = 10
    cuts = [1, 9]
    expected = 19
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is the leftmost required cut.
    n = 10
    cuts = [6, 9]
    expected = 14
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is the rightmost required cut.
    n = 10
    cuts = [1, 4]
    expected = 14
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is interior in an unsorted input.
    n = 10
    cuts = [8, 2, 5]
    expected = 20
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the second original example.
    n = 7
    cuts = [1, 3, 6]
    expected = 14
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut at every interior position on a short stick.
    n = 8
    cuts = list(range(1, 8))
    expected = 24
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Make all 100 required cuts to obtain 101 unit pieces.
    n = 101
    cuts = list(range(1, 101))
    expected = 680
    result = minimum_cost_to_cut_the_stick_memoization(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Compare orders for the four required cuts in the original example.
    n = 7
    cuts = [1, 3, 4, 5]
    expected = 16
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The smallest stick has one required cut.
    n = 2
    cuts = [1]
    expected = 2
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut at the smallest position on the longest stick.
    n = 100_000
    cuts = [1]
    expected = 100_000
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut at the largest position on the longest stick.
    n = 100_000
    cuts = [99_999]
    expected = 100_000
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Either first cut gives the same total.
    n = 10
    cuts = [1, 9]
    expected = 19
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is the leftmost required cut.
    n = 10
    cuts = [6, 9]
    expected = 14
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is the rightmost required cut.
    n = 10
    cuts = [1, 4]
    expected = 14
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest first cut is interior in an unsorted input.
    n = 10
    cuts = [8, 2, 5]
    expected = 20
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the second original example.
    n = 7
    cuts = [1, 3, 6]
    expected = 14
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cut at every interior position on a short stick.
    n = 8
    cuts = list(range(1, 8))
    expected = 24
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Make all 100 required cuts to obtain 101 unit pieces.
    n = 101
    cuts = list(range(1, 101))
    expected = 680
    result = minimum_cost_to_cut_the_stick_tabulation(n, cuts)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
