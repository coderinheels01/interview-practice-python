"""DP 36. Best Time to Buy and Sell Stock II

Problem Statement:
    Given a list of daily stock prices, return the maximum total profit
    from any number of trades. You can hold at most one share at a time.
    Sell any share you hold before buying another. Buying and selling on
    the same day is allowed. Return 0 if skipping all trades is best.

Constraints (takeUforward practice version):
    1 <= len(prices) <= 100_000
    0 <= prices[i] <= 10_000

Original Examples (takeUforward practice version):
    1. Input: prices = [9, 2, 6, 4, 7, 3]
       Output: 7
       Buy at 2 and sell at 6, then buy at 4 and sell at 7.

    2. Input: prices = [2, 3, 4, 5, 6]
       Output: 4
       Buy at 2 and sell at 6.

Added Practice Examples:
    1. Input: prices = [5]
       Output: 0
       A single price offers no profitable trade.

    2. Input: prices = [8, 5, 2]
       Output: 0
       Prices fall each day, so skip all trades.

    3. Input: prices = [0, 3, 3, 1, 4]
       Output: 6
       Buy at 0 and sell at 3, then buy at 1 and sell at 4.

Sources:
    https://www.youtube.com/watch?v=nGJmxkUJQGs
    https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock-ii
"""


def max_profit_recursion(prices: list[int]) -> int:
    """Return the maximum total profit from trading one share at a time.

    Args:
        prices: Daily stock prices in chronological order. Prices are nonnegative.

    Returns:
        The maximum total profit, or 0 if skipping all trades is best.

    The function reads prices without modifying the list.

    Approach:
        Exhaustive recursion

        1. Start on the first day without a share. The helper uses index
           for the current day and can_buy to tell whether a share is held.
        2. When there are no days left, return 0 because there are no more
           trades to make.
        3. If you can buy, compare buying today with skipping today.
           Buying subtracts today's price and leaves you holding a share
           on the next day. Skipping leaves you free to buy.
        4. If you hold a share, compare selling today with holding it.
           Selling adds today's price and lets you buy again on the next
           day. Holding keeps the share. Each branch returns the better
           of its two choices.

    Time Complexity:
        O(2 ** n), where n is the number of days. Each day branches into
        two choices until the recursion reaches the end of the list.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The call stack holds
        up to one call per day plus the base case.

    The exponential runtime and Python's recursion limit make this version
    unsuitable for the full 100,000-day input limit.
    """
    size: int = len(prices)

    def calculate_max_profit(index: int, can_buy: bool) -> int:
        # 2. Stop when there are no trading days left.
        if index == size:
            return 0
        # 3. Choose between buying today and waiting.
        if can_buy:
            return max(
                -prices[index] + calculate_max_profit(index=index + 1, can_buy=False),
                calculate_max_profit(index=index + 1, can_buy=True),
            )

        # 4. Choose between selling today and keeping the share.
        else:
            return max(
                prices[index] + calculate_max_profit(index=index + 1, can_buy=True),
                calculate_max_profit(index=index + 1, can_buy=False),
            )

    # 1. Start on the first day without a share.
    return calculate_max_profit(index=0, can_buy=True)


def max_profit_memoization(prices: list[int]) -> int:
    """Return the maximum total profit from trading one share at a time.

    Args:
        prices: A nonempty list of nonnegative daily prices in chronological order.

    Returns:
        The maximum total profit, or 0 if skipping all trades is best.

    The function reads prices without modifying the list.

    Approach:
        Top-down dynamic programming (memoization)

        1. Create a cache with two columns per day. Python uses True as
           column 1 for the state where you can buy, and False as column 0
           for the state where you already hold a share. Start on day 0
           without a share.
        2. Return 0 when there are no days left. The base case returns
           directly, so the extra row at index size is unused.
        3. Return the cached profit if the current state has already been
           computed. None marks an uncomputed state because 0 is a valid profit.
        4. If you can buy, compare buying today with waiting. Buying
           subtracts today's price and leaves you holding a share tomorrow.
           Store and return the better result.
        5. If you hold a share, compare selling today with holding it.
           Selling adds today's price and frees you to buy tomorrow.
           Store and return the better result.

    Time Complexity:
        O(n), where n is the number of days. Each day's two states are
        computed at most once, with constant work per state aside from
        the recursive calls.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The cache holds two
        entries per row, and the call stack grows by one frame per day.

    Python's default recursion limit prevents this version from handling
    the full 100,000-day input limit.
    """
    # 1. Allocate two cache entries per row.
    size: int = len(prices)
    profit_dp: list[list[int | None]] = [[None, None] for _ in range(size + 1)]

    def calculate_max_profit(index: int, can_buy: bool) -> int:
        # 2. Stop when there are no trading days left.
        if index == size:
            return 0

        # 3. Reuse the profit for a state already computed.
        if profit_dp[index][can_buy] is not None:
            return profit_dp[index][can_buy]

        # 4. Cache the better result of buying or waiting.
        if can_buy:
            profit_dp[index][can_buy] = max(
                -prices[index] + calculate_max_profit(index=index + 1, can_buy=False),
                calculate_max_profit(index=index + 1, can_buy=True),
            )
            return profit_dp[index][can_buy]
        # 5. Cache the better result of selling or holding.
        else:
            profit_dp[index][can_buy] = max(
                prices[index] + calculate_max_profit(index=index + 1, can_buy=True),
                calculate_max_profit(index=index + 1, can_buy=False),
            )
            return profit_dp[index][can_buy]

    # 1. Start on the first day without a share.
    return calculate_max_profit(index=0, can_buy=True)


def max_profit_tabulation(prices: list[int]) -> int:
    """Return the maximum total profit from trading one share at a time.

    Args:
        prices: A nonempty list of nonnegative daily prices in chronological order.

    Returns:
        The maximum total profit, or 0 if skipping all trades is best.

    The function reads prices without modifying the list.

    Approach:
        Bottom-up dynamic programming (tabulation)

        1. Create one row per day plus a final row for when no days remain.
           Column 1 is the best future profit when you can buy. Column 0
           is the best future profit when you already hold a share.
        2. Initialize both columns to 0 in a separate pass. The final row
           stays at 0 because there are no trading days left.
        3. Work backward so the next day's results are ready. If you can
           buy today, compare paying today's price and holding tomorrow
           with skipping today and staying free to buy tomorrow.
        4. If you already hold a share, compare selling at today's price
           and being free to buy tomorrow with carrying the share into
           tomorrow. Store the better result for each state.
        5. Return row 0, column 1. Trading starts on the first day
           without a share, so you are free to buy.

    Time Complexity:
        O(n), where n is the number of days. Initialization and the backward
        pass each do constant work per row.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The table stores two
        profit values per day and two more for the final row.
    """
    # 1. Allocate two states per day and one extra row for the base case.
    size: int = len(prices)
    profit_dp: list[list[int | None]] = [[None, None] for _ in range(size + 1)]

    # 2. Initialize both states to zero.
    profit_dp[size][0] = 0
    profit_dp[size][1] = 0

    for index in range(size - 1, -1, -1):
        # 3. Compare buying today with waiting.
        profit_dp[index][1] = max(
            -prices[index] + profit_dp[index + 1][0],
            profit_dp[index + 1][1],
        )

        # 4. Compare selling today with holding the share.
        profit_dp[index][0] = max(
            prices[index] + profit_dp[index + 1][1],
            profit_dp[index + 1][0],
        )

    # 5. Start on day zero without a share.
    return profit_dp[0][1]


def max_profit_tabulation_space_optimized(prices: list[int]) -> int:
    """Return the maximum total profit from trading one share at a time.

    Args:
        prices: A nonempty list of nonnegative daily prices in chronological order.

    Returns:
        The maximum total profit, or 0 if skipping all trades is best.

    The function reads prices without modifying the list.

    Approach:
        Bottom-up dynamic programming with rolling rows

        1. Initialize the row for the day after the last price to [0, 0].
           Column 0 represents holding a share, and column 1 represents
           being free to buy. Both have zero future profit at that point.
        2. Walk backward through the prices, creating a current row for
           each day. If you can buy, compare buying today with waiting.
           Buying subtracts today's price and uses tomorrow's holding state.
        3. If you hold a share, compare selling today with holding it.
           Selling adds today's price and uses tomorrow's free-to-buy state.
        4. After computing both states from the same next-day row, carry
           the completed row into the next iteration.
        5. Return column 1 for day 0 because you start without a share.

    Time Complexity:
        O(n), where n is the number of days. Each day computes two states
        in constant time.

    Space Complexity:
        O(1) auxiliary space, excluding the input. The current and next
        rows each store two profit values.
    """
    # 1. Set both states to zero when there are no trading days left.
    size: int = len(prices)
    next_day_profit: list[int] = [0, 0]

    for index in range(size - 1, -1, -1):
        # 2. Start today's row and compare buying with waiting.
        curr_profit_dp: list[int] = [0, 0]

        curr_profit_dp[1] = max(-prices[index] + next_day_profit[0], next_day_profit[1])
        # 3. Compare selling with holding the share.
        curr_profit_dp[0] = max(prices[index] + next_day_profit[1], next_day_profit[0])

        # 4. Carry today's completed row forward in the backward loop.
        next_day_profit = curr_profit_dp

    # 5. Read the result for day zero without a share.
    return next_day_profit[1]


def solve() -> None:
    prices = [9, 2, 6, 4, 7, 3]
    expected = 7
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single day at the minimum price.
    prices = [0]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices rise throughout the period.
    prices = [2, 3, 4, 5, 6]
    expected = 4
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices fall throughout the period.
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

    # A profitable trade ends before the last day.
    prices = [1, 5, 4, 2]
    expected = 4
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip early days, then complete two profitable trades.
    prices = [8, 6, 2, 5, 1, 4]
    expected = 6
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Trade across a plateau and again after a drop.
    prices = [0, 3, 3, 1, 4]
    expected = 6
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Buy at the minimum and sell at the maximum.
    prices = [0, 10_000]
    expected = 10_000
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The maximum price occurs before the minimum.
    prices = [10_000, 0]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Accumulate several trades at the price limits.
    prices = [0, 10_000] * 8
    expected = 80_000
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [9, 2, 6, 4, 7, 3]
    expected = 7
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single day at the minimum price.
    prices = [0]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices rise throughout the period.
    prices = [2, 3, 4, 5, 6]
    expected = 4
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Prices fall throughout the period.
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

    # A profitable trade ends before the last day.
    prices = [1, 5, 4, 2]
    expected = 4
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip early days, then complete two profitable trades.
    prices = [8, 6, 2, 5, 1, 4]
    expected = 6
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Trade across a plateau and again after a drop.
    prices = [0, 3, 3, 1, 4]
    expected = 6
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Buy at the minimum and sell at the maximum.
    prices = [0, 10_000]
    expected = 10_000
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The maximum price occurs before the minimum.
    prices = [10_000, 0]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Accumulate several trades at the price limits.
    prices = [0, 10_000] * 8
    expected = 80_000
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeat profitable trades within Python's default recursion limit.
    prices = [0, 10_000] * 256
    expected = 2_560_000
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [9, 2, 6, 4, 7, 3]
    expected = 7
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [10_000]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [2, 3, 4, 5, 6]
    expected = 4
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [8, 5, 2]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [3, 3, 3]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [1, 5, 4, 2]
    expected = 4
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [8, 6, 2, 5, 1, 4]
    expected = 6
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0, 3, 3, 1, 4]
    expected = 6
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0, 10_000]
    expected = 10_000
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [10_000, 0]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0, 10_000] * 50_000
    expected = 500_000_000
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [10_000] * 100_000
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [9, 2, 6, 4, 7, 3]
    expected = 7
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [10_000]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [2, 3, 4, 5, 6]
    expected = 4
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [8, 5, 2]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [3, 3, 3]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [1, 5, 4, 2]
    expected = 4
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [8, 6, 2, 5, 1, 4]
    expected = 6
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0, 3, 3, 1, 4]
    expected = 6
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0, 10_000]
    expected = 10_000
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [10_000, 0]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0, 10_000] * 50_000
    expected = 500_000_000
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [10_000] * 100_000
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
