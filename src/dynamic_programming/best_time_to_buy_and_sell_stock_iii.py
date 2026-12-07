"""DP 37. Best Time to Buy and Sell Stock III

Problem Statement:
    Given a list of daily stock prices, return the maximum total profit
    from at most two transactions. Each transaction is one purchase
    followed by one sale. You may hold only one share at a time, so sell
    it before buying another. Buying and selling on the same day is
    allowed. Return 0 if skipping all trades is best.

Constraints (takeUforward practice version):
    1 <= len(prices) <= 100_000
    0 <= prices[i] <= 1_000_000

Original Examples (takeUforward practice version):
    1. Input: prices = [4, 2, 7, 1, 11, 5]
       Output: 15
       Buy at 2 and sell at 7, then buy at 1 and sell at 11.

    2. Input: prices = [1, 3, 2, 8, 4, 9]
       Output: 12
       Buy at 1 and sell at 8, then buy at 4 and sell at 9.

Added Practice Examples:
    1. Input: prices = [8, 5, 2]
       Output: 0
       Every later price is lower, so skip all trades.

    2. Input: prices = [1, 2, 3, 4]
       Output: 3
       Buying at 1 and selling at 4 earns the maximum in a single trade.

    3. Input: prices = [0, 4, 0, 3, 0, 5]
       Output: 9
       Choose the trades earning 4 and 5. The third trade would exceed the limit.

Sources:
    https://www.youtube.com/watch?v=-uQGzhYj8BQ
    https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock-iii
"""


def max_profit_recursion(prices: list[int]) -> int:
    size: int = len(prices)

    def calculate_max_profit(
        index: int, can_buy: bool, remaining_transactions: int
    ) -> int:
        if index == size or remaining_transactions == 0:
            return 0

        if can_buy:
            return max(
                -prices[index]
                + calculate_max_profit(
                    index=index + 1,
                    can_buy=False,
                    remaining_transactions=remaining_transactions,
                ),
                calculate_max_profit(
                    index=index + 1,
                    can_buy=True,
                    remaining_transactions=remaining_transactions,
                ),
            )
        else:
            return max(
                prices[index]
                + calculate_max_profit(
                    index=index + 1,
                    can_buy=True,
                    remaining_transactions=remaining_transactions - 1,
                ),
                calculate_max_profit(
                    index=index + 1,
                    can_buy=False,
                    remaining_transactions=remaining_transactions,
                ),
            )

    return calculate_max_profit(index=0, can_buy=True, remaining_transactions=2)


def max_profit_memoization(prices: list[int]) -> int:
    """Return the maximum profit from at most two stock transactions.

    Args:
        prices: A nonempty list of nonnegative daily prices in chronological order.

    Returns:
        The maximum total profit, or 0 if skipping all trades is best.

    The function reads prices without modifying the list.

    Approach:
        Top-down dynamic programming (memoization)

        1. Allocate a cache indexed by day, whether you can buy, and the
           number of completed transactions. Python uses False as index 0
           for holding a share and True as index 1 for being free to buy.
           The innermost list has slots for zero and one completed trade.
           Start on day zero with no share and no completed trades.
        2. Return 0 when the days run out or two trades are complete.
           This happens before any cache lookup, so the allocated last
           row is unused and two completed trades need no cache slot.
        3. Reuse a cached result if available. None marks a state that
           has yet to be computed, since zero is a valid profit.
        4. If you can buy, compare paying today's price and holding a
           share tomorrow with skipping today. Cache the better result.
        5. If you hold a share, compare selling today with carrying it
           into tomorrow. Only selling adds to the completed count.
           Cache the better result.

    Time Complexity:
        O(n), where n is the number of days. Each day has at most four
        cached states and each state evaluates two choices.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The cache has four
        slots per row and the call stack grows by one frame per day.

    Python's default recursion limit prevents this version from handling
    the full 100,000-day input limit.
    """
    # 1. Allocate slots for both holding states and completed-trade counts.
    size: int = len(prices)
    max_profit_dp: list[list[list[int | None]]] = [
        [[None, None] for _ in range(2)] for _ in range(size + 1)
    ]
    max_profit_dp[size][0][0] = max_profit_dp[size][1][0] = 0

    def calculate_max_profit(
        index: int, can_buy: bool, completed_transactions: int
    ) -> int:
        # 2. Stop before indexing the cache if no trades can remain.
        if index == size or completed_transactions == 2:
            return 0
        # 3. Reuse the result for this exact state.
        if max_profit_dp[index][can_buy][completed_transactions] is not None:
            return max_profit_dp[index][can_buy][completed_transactions]

        # 4. Cache the better result of buying or waiting.
        if can_buy:
            max_profit_dp[index][can_buy][completed_transactions] = max(
                -prices[index]
                + calculate_max_profit(
                    index=index + 1,
                    can_buy=False,
                    completed_transactions=completed_transactions,
                ),
                calculate_max_profit(
                    index=index + 1,
                    can_buy=True,
                    completed_transactions=completed_transactions,
                ),
            )
            return max_profit_dp[index][can_buy][completed_transactions]
        # 5. Cache the better result of selling or holding.
        else:
            max_profit_dp[index][can_buy][completed_transactions] = max(
                prices[index]
                + calculate_max_profit(
                    index=index + 1,
                    can_buy=True,
                    completed_transactions=completed_transactions + 1,
                ),
                calculate_max_profit(
                    index=index + 1,
                    can_buy=False,
                    completed_transactions=completed_transactions,
                ),
            )
            return max_profit_dp[index][can_buy][completed_transactions]

    # 1. Start without a share or any completed trades.
    return calculate_max_profit(index=0, can_buy=True, completed_transactions=0)


def max_profit_tabulation(prices: list[int]) -> int:
    """Return the maximum profit from at most two stock transactions.

    Args:
        prices: Nonnegative daily stock prices in chronological order.

    Returns:
        The maximum total profit, or 0 if no profitable trade is possible.

    The function reads prices without modifying the list.

    Approach:
        Bottom-up dynamic programming (tabulation)

        1. Build a table indexed by day, whether you can buy, and the
           number of completed trades. State 1 means you can buy, and
           state 0 means you hold a share. The day after the last price
           and the slot for two completed trades stay at zero because no
           further profit is possible in either case.
        2. Work backward so the next day's results are ready. For each
           completed count below the limit, compare buying today with
           skipping. Buying subtracts today's price and moves to the
           holding state without changing the completed count.
        3. For the holding state, compare selling today with waiting.
           Selling adds today's price and advances the completed count.
           The second sale reads the zero-profit slot for two completed trades.
        4. Return the result for day zero with no share and no completed trades.

    Time Complexity:
        O(n), where n is the number of days. Each day evaluates two
        choices for each of four states below the fixed trade limit.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The table stores two
        holding states and three completed-trade counts per row.
    """
    # 1. Allocate the table with zero-profit base cases.
    size: int = len(prices)
    transaction_limit: int = 2
    max_profit_dp: list[list[list[int]]] = [
        [[0] * (transaction_limit + 1) for _ in range(2)] for _ in range(size + 1)
    ]

    # 2. Work backward and compare buying with skipping.
    for index in range(size - 1, -1, -1):
        for completed_transactions in range(1, transaction_limit + 1):
            max_profit_dp[index][1][completed_transactions] = max(
                -prices[index] + max_profit_dp[index + 1][0][completed_transactions],
                max_profit_dp[index + 1][1][completed_transactions],
            )
            # 3. Compare selling and completing a trade with holding.
            max_profit_dp[index][0][completed_transactions] = max(
                prices[index] + max_profit_dp[index + 1][1][completed_transactions - 1],
                max_profit_dp[index + 1][0][completed_transactions],
            )

    # 4. Read the result for the initial trading state.
    return max_profit_dp[0][1][2]


def max_profit_tabulation_space_optimized(prices: list[int]) -> int:
    """Return the maximum profit from at most two stock transactions.

    Approach:
        Bottom-up dynamic programming with two reusable day buffers.

        1. Each buffer stores the best future profit for both holding
           states and for zero, one, or two remaining transactions.
           State 1 means you can buy, and state 0 means you hold a share.
           The zero-transactions column stays at zero.
        2. Work backward through the prices. Read the next day's values
           and write the current day's values into a separate buffer.
           Buying keeps the remaining count the same. Selling reduces
           it by one. In either state, also consider skipping the day.
        3. Swap the buffers after filling the current day. Its results
           become the next-day values for the following iteration, and
           the old next-day buffer becomes available for reuse.
        4. After the final swap, return the day-zero profit for the
           state with no share and two remaining transactions.

    Time Complexity:
        O(n), where n is the number of days.

    Space Complexity:
        O(1) auxiliary space for the two fixed-size buffers.
    """
    size: int = len(prices)
    transaction_limit: int = 2
    next_day_max_profit_dp: list[list[int]] = [
        [0] * (transaction_limit + 1) for _ in range(2)
    ]
    curr_max_profit_dp: list[list[int]] = [
        [0] * (transaction_limit + 1) for _ in range(2)
    ]
    for index in range(size - 1, -1, -1):
        for completed_transactions in range(1, transaction_limit + 1):
            curr_max_profit_dp[1][completed_transactions] = max(
                -prices[index] + next_day_max_profit_dp[0][completed_transactions],
                next_day_max_profit_dp[1][completed_transactions],
            )
            curr_max_profit_dp[0][completed_transactions] = max(
                prices[index] + next_day_max_profit_dp[1][completed_transactions - 1],
                next_day_max_profit_dp[0][completed_transactions],
            )
        next_day_max_profit_dp, curr_max_profit_dp = (
            curr_max_profit_dp,
            next_day_max_profit_dp,
        )

    return next_day_max_profit_dp[1][2]


def solve() -> None:
    prices = [4, 2, 7, 1, 11, 5]
    expected = 15
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price.
    prices = [0]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price.
    prices = [1_000_000]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices fall every day.
    prices = [8, 5, 2]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices stay flat.
    prices = [3, 3, 3]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One trade captures the entire rise.
    prices = [1, 2, 3, 4]
    expected = 3
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two trades beat any single trade.
    prices = [1, 3, 2, 8, 4, 9]
    expected = 12
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the middle opportunity to stay within the cap.
    prices = [0, 4, 0, 3, 0, 5]
    expected = 9
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Combine early rises into one trade to reserve the second for later.
    prices = [1, 4, 3, 7, 2, 9]
    expected = 13
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip early days and trade across repeated lows.
    prices = [9, 9, 2, 2, 6, 1, 1, 5]
    expected = 8
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The most expensive day comes before the cheapest.
    prices = [1_000_000, 0]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two trades each earn the maximum price difference.
    prices = [0, 1_000_000] * 8
    expected = 2_000_000
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [4, 2, 7, 1, 11, 5]
    expected = 15
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price.
    prices = [0]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price.
    prices = [1_000_000]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices fall every day.
    prices = [8, 5, 2]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices stay flat.
    prices = [3, 3, 3]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One trade captures the entire rise.
    prices = [1, 2, 3, 4]
    expected = 3
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two trades beat any single trade.
    prices = [1, 3, 2, 8, 4, 9]
    expected = 12
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the middle opportunity to stay within the cap.
    prices = [0, 4, 0, 3, 0, 5]
    expected = 9
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Combine early rises into one trade to reserve the second for later.
    prices = [1, 4, 3, 7, 2, 9]
    expected = 13
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip early days and trade across repeated lows.
    prices = [9, 9, 2, 2, 6, 1, 1, 5]
    expected = 8
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The most expensive day comes before the cheapest.
    prices = [1_000_000, 0]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two trades each earn the maximum price difference.
    prices = [0, 1_000_000] * 8
    expected = 2_000_000
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Enforce the two-trade cap across 512 days.
    prices = [0, 1_000_000] * 256
    expected = 2_000_000
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [4, 2, 7, 1, 11, 5]
    expected = 15
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price.
    prices = [0]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price.
    prices = [1_000_000]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices fall every day.
    prices = [8, 5, 2]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices stay flat.
    prices = [3, 3, 3]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One trade captures the entire rise.
    prices = [1, 2, 3, 4]
    expected = 3
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two trades beat any single trade.
    prices = [1, 3, 2, 8, 4, 9]
    expected = 12
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the middle opportunity to stay within the cap.
    prices = [0, 4, 0, 3, 0, 5]
    expected = 9
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Combine early rises into one trade to reserve the second for later.
    prices = [1, 4, 3, 7, 2, 9]
    expected = 13
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip early days and trade across repeated lows.
    prices = [9, 9, 2, 2, 6, 1, 1, 5]
    expected = 8
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The most expensive day comes before the cheapest.
    prices = [1_000_000, 0]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two trades each earn the maximum price difference.
    prices = [0, 1_000_000] * 8
    expected = 2_000_000
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Enforce the two-trade cap across the maximum number of days.
    prices = [0, 1_000_000] * 50_000
    expected = 2_000_000
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    space_optimized_cases = [
        ("two profitable trades", [4, 2, 7, 1, 11, 5], 15),
        ("one day at the minimum price", [0], 0),
        ("one day at the maximum price", [1_000_000], 0),
        ("falling prices", [8, 5, 2], 0),
        ("flat prices", [3, 3, 3], 0),
        ("one trade captures the entire rise", [1, 2, 3, 4], 3),
        ("two trades beat any single trade", [1, 3, 2, 8, 4, 9], 12),
        ("skip the middle opportunity", [0, 4, 0, 3, 0, 5], 9),
        ("combine early rises into one trade", [1, 4, 3, 7, 2, 9], 13),
        ("trade across repeated lows", [9, 9, 2, 2, 6, 1, 1, 5], 8),
        ("maximum price before minimum price", [1_000_000, 0], 0),
        ("two trades earn the maximum price difference", [0, 1_000_000] * 8, 2_000_000),
        ("two-trade cap across 100,000 days", [0, 1_000_000] * 50_000, 2_000_000),
    ]
    for description, prices, expected in space_optimized_cases:
        result = max_profit_tabulation_space_optimized(prices)
        assert result == expected, f"{description}: expected {expected}, got {result}"
        print(f"Expected: {expected}")
        print(f"Result: {result}")


if __name__ == "__main__":
    solve()
