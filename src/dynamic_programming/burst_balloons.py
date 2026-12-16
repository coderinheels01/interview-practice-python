"""DP 51. Burst Balloons

Problem Statement:
    Given a list of balloon values, burst every balloon in any order.
    When you burst a balloon, multiply its value by the values of its
    nearest remaining neighbors on the left and right. That product
    is the number of coins you earn. Use 1 for a missing neighbor.
    After a burst, the remaining balloons close the gap. Return the
    maximum total coins you can earn.

Constraints (takeUforward practice version):
    1 <= len(nums) <= 300
    1 <= nums[i] <= 100

Original Examples:
    1. Input: nums = [3, 1, 5, 8]
       Output: 167
       Burst the balloons valued 1, 5, 3, and 8 in that order to
       earn 15 + 120 + 24 + 8 coins.

    2. Input: nums = [1, 2, 3, 4]
       Output: 40
       Burst the balloons valued 3, 2, 1, and 4 in that order to
       earn 24 + 8 + 4 + 4 coins.

Added Practice Examples:
    1. Input: nums = [7]
       Output: 7
       Both neighbors are missing, so the only burst earns 1 * 7 * 1.

    2. Input: nums = [2, 4]
       Output: 12
       Burst 2 for 8 coins, then burst the remaining 4 for 4 coins.

    3. Input: nums = [2, 3, 2]
       Output: 18
       Burst the middle balloon for 12 coins. Bursting the remaining
       balloons earns 4 and 2 more coins.

Sources:
    https://www.youtube.com/watch?v=Yz4LlDSlkns
    https://takeuforward.org/practice/dsa/burst-balloons
"""


def burst_balloons_recursion(nums: list[int]) -> int:
    """Return the maximum coins earned by bursting every balloon.

    Args:
        nums: A list of 1 to 300 balloon values, each from 1 to 100.
            The function leaves this list unchanged.

    Returns:
        The highest total over all burst orders. A single balloon earns
        its own value because both missing neighbors count as 1.

    Approach:
        Divide and Conquer

        1. Copy the values into a new list with a 1 at each end. These
           extra values stand in for missing neighbors and never burst.
        2. Solve one range at a time, including both endpoints. Assume the
           balloons just outside it stay in place. An empty range earns zero.
        3. Try each balloon as the last one to burst in the range. While it
           remains, it separates the two sides. Bursting a balloon on one
           side cannot change the neighbors on the other side.
        4. Add the best totals from both sides to the final burst's reward.
           By then, the chosen balloon touches both outside neighbors.
           For example, in [3, 1, 5, 8], choosing 5 last in the range [1, 5]
           earns 3 * 1 * 5 = 15 first, then 3 * 5 * 8 = 120, totaling 135.
        5. Return the highest total among all choices for the last balloon.
        6. Start with indices 1 through size to include every real balloon.

    Time Complexity:
        O(3^n), where n is the number of balloons. Trying every last balloon
        calls each smaller range size twice, tripling the total call count
        with each added balloon. This is impractical for 300 balloons.

    Space Complexity:
        O(n) extra space, excluding the input. The padded list holds n + 2
        values, and the call stack grows by at most one level per balloon.
    """
    # 1. Save the original count and add a boundary on each side.
    size: int = len(nums)
    padded_nums = [1] + nums + [1]

    def find_max_coins(start_index: int, end_index: int) -> int:
        # 2. An empty range earns no coins.
        if start_index > end_index:
            return 0
        # 3. Try every possible last balloon in this range.
        max_coins: int = 0
        for last_index in range(start_index, end_index + 1):
            # 4. Add the final burst reward and the best totals on both sides.
            coins: int = (
                padded_nums[start_index - 1]
                * padded_nums[last_index]
                * padded_nums[end_index + 1]
                + find_max_coins(start_index=start_index, end_index=last_index - 1)
                + find_max_coins(start_index=last_index + 1, end_index=end_index)
            )
            # 5. Track the best total across all choices.
            max_coins = max(max_coins, coins)
        return max_coins

    # 6. Solve the full range, excluding the two added boundaries.
    return find_max_coins(start_index=1, end_index=size)


def burst_balloons_memoization(nums: list[int]) -> int:
    """Return the maximum coins earned by bursting every balloon.

    Args:
        nums: A list of 1 to 300 balloon values, each from 1 to 100.
            The function leaves this list unchanged.

    Returns:
        The highest total across all burst orders. A single balloon earns
        its own value because each missing neighbor contributes 1.

    Approach:
        Top-Down Interval Dynamic Programming with Memoization

        1. Add a 1 at each end of a copy of nums to represent missing
           neighbors. The real balloons now occupy indices 1 through size.
        2. Use max_coin_dp[start_index][end_index] to store the best total
           for each range, including both endpoints. None means the range
           has yet to be solved. Each row is a separate list so updating
           one starting index leaves the others unchanged.
        3. Return zero for an empty range. Otherwise, reuse its saved total
           if available. The two indices are enough to identify the problem
           because the balloons just outside the range always stay in place
           while this range is cleared.
        4. Try each balloon as the last one to burst in the range. It stays
           between the two sides until both are empty, so bursts on one
           side cannot change the neighbors on the other side.
        5. Add the best totals from both sides to the final burst's reward.
           For example, in [3, 1, 5, 8], try bursting 5 last in the range
           [1, 5]. Bursting 1 earns 3 * 1 * 5 = 15. Now 3 and 8 surround
           5, so the final burst earns 3 * 5 * 8 = 120, for 135 in total.
        6. Save the highest total after trying every choice. The next call
           for this range can return that number without repeating the loop.
        7. Solve the full range of real balloons, leaving both added 1s
           outside the range.

    Time Complexity:
        O(n³), where n is the number of balloons. The function solves O(n²)
        ranges once each and tries up to n last balloons per range.

    Space Complexity:
        O(n²) extra space, excluding the input. The table uses O(n²) space,
        and the padded list and recursive call stack each use O(n) space.
    """
    # 1. Add boundaries without modifying nums.
    size: int = len(nums)
    padded_nums = [1] + nums + [1]
    # 2. Start with a separate row for each possible starting index.
    max_coin_dp: list[list[int | None]] = [[None] * (size + 1) for _ in range(size + 1)]

    def find_max_coins(start_index: int, end_index: int) -> int:
        # 3. Handle empty ranges and reuse previously computed totals.
        if start_index > end_index:
            return 0

        if max_coin_dp[start_index][end_index] is not None:
            return max_coin_dp[start_index][end_index]

        # 4. Try each balloon as the last one in this range.
        max_coins: int = 0
        for last_index in range(start_index, end_index + 1):
            # 5. Combine the final burst reward with both smaller totals.
            coins: int = (
                padded_nums[start_index - 1]
                * padded_nums[last_index]
                * padded_nums[end_index + 1]
                + find_max_coins(start_index=start_index, end_index=last_index - 1)
                + find_max_coins(start_index=last_index + 1, end_index=end_index)
            )
            max_coins = max(max_coins, coins)
        # 6. Save the best total for future calls.
        max_coin_dp[start_index][end_index] = max_coins
        return max_coins

    # 7. Include every real balloon.
    return find_max_coins(start_index=1, end_index=size)


def burst_balloons_tabulation(nums: list[int]) -> int:
    """Return the maximum coins earned by bursting every balloon.

    Args:
        nums: A list of 1 to 300 balloon values, each from 1 to 100.
            The function leaves the original list unchanged.

    Returns:
        The highest total across all burst orders. A single balloon earns
        its own value because both missing neighbors count as 1.

    Approach:
        Bottom-Up Interval Dynamic Programming (Tabulation)

        1. Copy the balloons into a list with a 1 at each end. These extra
           values stand in for missing neighbors and never burst.
        2. Let max_coin_dp[start_index][end_index] hold the best total for
           bursting every balloon from start_index through end_index while
           the two outside neighbors stay in place. Empty ranges earn zero,
           so their cells can keep the table's initial value.
        3. Move the start index from right to left and the end index from
           left to right. The right subrange starts later, so its row is
           ready. The left subrange ends earlier, so its value is already
           available in the current row.
        4. Try each balloon as the last one to burst in this range. It keeps
           the two sides apart until both are empty, so each side can earn
           its best total independently.
        5. Add both sides' totals to the reward for the last burst. Its
           neighbors are now the balloons just outside the range. For
           example, in [3, 1, 5, 8], try 5 last in the range [1, 5]. The
           left side earns 3 * 1 * 5 = 15 and the empty right side earns
           zero. Bursting 5 earns 3 * 5 * 8 = 120, giving 135 in total.
        6. Store the highest total for this range after trying every choice.
        7. Return the cell covering all real balloons, from 1 through size.

    Time Complexity:
        O(n³), where n is the number of balloons. The algorithm fills O(n²)
        ranges and tries up to n choices for the last balloon in each.

    Space Complexity:
        O(n²) extra space, excluding the input. The table uses O(n²) space
        and the padded list uses O(n) space.
    """
    # 1. Add a 1 on each side to represent missing neighbors.
    size: int = len(nums)
    padded_nums: list[int] = [1] + nums + [1]
    # 2. Initialize all cells to zero so empty ranges earn zero.
    max_coin_dp: list[list[int]] = [[0] * (size + 2) for _ in range(size + 2)]

    # 3. Fill later rows first, then move across each row.
    for start_index in range(size, 0, -1):
        for end_index in range(start_index, size + 1):
            # 4. Try each balloon as the last one in this range.
            max_coins: int = 0
            for last_index in range(start_index, end_index + 1):
                # 5. Add the final burst reward and both sides’ best totals.
                coins: int = (
                    padded_nums[start_index - 1]
                    * padded_nums[last_index]
                    * padded_nums[end_index + 1]
                    + max_coin_dp[start_index][last_index - 1]
                    + max_coin_dp[last_index + 1][end_index]
                )
                max_coins = max(max_coins, coins)
            # 6. Save the best total for use in larger ranges.
            max_coin_dp[start_index][end_index] = max_coins

    # 7. Read the answer for the full range of real balloons.
    return max_coin_dp[1][size]


def solve() -> None:
    nums = [3, 1, 5, 8]
    expected = 167
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1]
    expected = 1
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100]
    expected = 100
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [2, 4]
    expected = 12
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [4, 2]
    expected = 12
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [2, 3, 2]
    expected = 18
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1, 100, 1]
    expected = 300
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100, 1, 100]
    expected = 20100
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1, 2, 3, 4]
    expected = 40
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [4, 3, 2, 1]
    expected = 40
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [7, 2, 9, 2, 5, 1]
    expected = 580
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1] * 10
    expected = 10
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100] * 12
    expected = 10010100
    result = burst_balloons_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [3, 1, 5, 8]
    expected = 167
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1]
    expected = 1
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100]
    expected = 100
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [2, 4]
    expected = 12
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [4, 2]
    expected = 12
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [2, 3, 2]
    expected = 18
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1, 100, 1]
    expected = 300
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100, 1, 100]
    expected = 20100
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1, 2, 3, 4]
    expected = 40
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [4, 3, 2, 1]
    expected = 40
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [7, 2, 9, 2, 5, 1]
    expected = 580
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1] * 300
    expected = 300
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100] * 300
    expected = 298010100
    result = burst_balloons_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [3, 1, 5, 8]
    expected = 167
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1]
    expected = 1
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100]
    expected = 100
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [2, 4]
    expected = 12
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [4, 2]
    expected = 12
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [2, 3, 2]
    expected = 18
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1, 100, 1]
    expected = 300
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100, 1, 100]
    expected = 20100
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1, 2, 3, 4]
    expected = 40
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [4, 3, 2, 1]
    expected = 40
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [7, 2, 9, 2, 5, 1]
    expected = 580
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [1] * 300
    expected = 300
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    nums = [100] * 300
    expected = 298010100
    result = burst_balloons_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
