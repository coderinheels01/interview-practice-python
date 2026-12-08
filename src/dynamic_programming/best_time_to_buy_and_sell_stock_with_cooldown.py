"""DP 39. Best Time to Buy and Sell Stock with Cooldown

Problem Statement:
    Given a list of daily stock prices, return the maximum total profit.
    You may complete any number of trades, but you can hold at most one
    share at a time. After selling, you must wait through the next day
    before buying again. Return 0 if skipping all trades is best.

Constraints (takeUforward practice version):
    1 <= len(prices) <= 5_000
    0 <= prices[i] <= 1_000

Original Examples:
    1. Input: prices = [1, 2, 3, 0, 2]
       Output: 3
       Buy at 1 and sell at 2. Wait through the day priced at 3,
       then buy at 0 and sell at 2.

    2. Input: prices = [1]
       Output: 0
       There is no later day to sell.

Added Practice Examples:
    1. Input: prices = [5, 4, 3, 2]
       Output: 0
       Prices fall every day, so skip all trades.

    2. Input: prices = [2, 5, 0, 4]
       Output: 4
       Selling at 5 prevents buying at 0 the next day. The best
       choice is to skip the first rise and buy at 0 to sell at 4.

    3. Input: prices = [0, 4, 0, 0, 5]
       Output: 9
       Buy at 0 and sell at 4. Skip the next day, then buy at 0
       and sell at 5.

Sources:
    https://www.youtube.com/watch?v=IGIe46xw3YY
    https://takeuforward.org/dynamic-programming/practice/best-time-to-buy-and-sell-stock-with-cooldown
"""


def max_profit_recursion(prices: list[int]) -> int:
    """Return the maximum stock profit with a one-day cooldown after each sale.

    Args:
        prices: Nonnegative daily stock prices in chronological order.

    Returns:
        The maximum total profit, or zero if skipping all trades is best.

    The function reads prices without modifying them. Long inputs can
    exceed Python's default recursion limit.

    Approach:
        Exhaustive recursion.

        1. Start on day zero without a share. Each recursive call tracks
           the current day and whether you are free to buy.
        2. Return zero additional profit once the day reaches or passes
           the end of the list. Selling on the last day can jump past it.
        3. If you can buy, compare buying with skipping. Buying subtracts
           today's price and leaves you holding a share. Skipping keeps
           you free to buy. Both choices advance one day.
        4. If you hold a share, compare selling with holding. Selling
           adds today's price and advances two days so the next day is
           spent in cooldown. For example, selling on day 1 lets you
           buy again on day 3. Holding advances one day.

    Time Complexity:
        O(2^n) upper bound, where n is the number of days. Each call
        can branch into two choices, and each choice advances the day.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The recursion stack
        can contain one call per day because skipping advances one day.
    """
    size: int = len(prices)

    def calculate_max_profit(index: int, can_buy: bool) -> int:
        # 2. Stop when there are no trading days left.
        if index >= size:
            return 0

        # 3. Compare buying with skipping.
        if can_buy:
            buy_tody: int = -prices[index] + calculate_max_profit(
                index=index + 1, can_buy=False
            )

            skip_today: int = calculate_max_profit(index=index + 1, can_buy=True)
            return max(buy_tody, skip_today)

        # 4. Compare selling with a cooldown against holding another day.
        sell_today: int = prices[index] + calculate_max_profit(
            index=index + 2, can_buy=True
        )

        hold_today: int = calculate_max_profit(index=index + 1, can_buy=False)

        return max(sell_today, hold_today)

    # 1. Start on day zero without a share.
    return calculate_max_profit(index=0, can_buy=True)


def max_profit_memoization(prices: list[int]) -> int:
    """Return the maximum stock profit with a one-day cooldown after each sale.

    Args:
        prices: Nonnegative daily stock prices in chronological order.

    Returns:
        The maximum total profit, or zero if skipping all trades is best.

    The function reads prices without modifying them. Long inputs can
    exceed Python's default recursion limit.

    Approach:
        Top-down dynamic programming (memoization).

        1. Create a cache indexed by day and whether you can buy.
           Start each entry at None so a computed profit of zero
           can be recognized as a cached result.
        2. Return zero when the day reaches or passes the end of
           the list. Otherwise, return the cached profit if available.
        3. If you can buy, compare paying today's price with skipping
           the day. Both choices advance one day. Buying leaves you
           holding a share. Cache the better result.
        4. If you hold a share, compare selling with holding. Selling
           adds today's price and advances two days to enforce the
           cooldown. Holding advances one day. Cache the better result.
        5. Start on day zero without a share.

    Time Complexity:
        O(n), where n is the number of days. Each day has two states,
        and each state takes constant work once its choices are available.

    Space Complexity:
        O(n) auxiliary space, excluding the input. Both the cache
        and the recursion stack grow with the number of days.
    """
    # 1. Allocate the cache for both trading states.
    size: int = len(prices)
    max_profit_dp: list[list[int | None]] = [[None, None] for _ in range(size + 1)]

    def calculate_max_profit(index: int, can_buy: bool) -> int:
        # 2. Stop at the end or reuse a cached result.
        if index >= size:
            return 0

        if max_profit_dp[index][can_buy] is not None:
            return max_profit_dp[index][can_buy]

        # 3. Cache the better result from buying or skipping.
        if can_buy:
            buy_today: int = -prices[index] + calculate_max_profit(
                index=index + 1, can_buy=False
            )
            skip_today: int = calculate_max_profit(index=index + 1, can_buy=True)
            max_profit_dp[index][can_buy] = max(buy_today, skip_today)

            return max_profit_dp[index][can_buy]
        else:
            # 4. Cache the better result from selling or holding.
            sell_today: int = prices[index] + calculate_max_profit(
                index=index + 2, can_buy=True
            )
            hold_today: int = calculate_max_profit(index=index + 1, can_buy=False)
            max_profit_dp[index][can_buy] = max(sell_today, hold_today)

            return max_profit_dp[index][can_buy]

    # 5. Start on day zero without a share.
    return calculate_max_profit(index=0, can_buy=True)


def max_profit_tabulation(prices: list[int]) -> int:
    size: int = len(prices)
    max_profit_dp: list[list[int]] = [[0, 0] for _ in range(size + 2)]
    can_buy: int = 1
    can_sell: int = 0

    for index in range(size - 1, -1, -1):
        max_profit_dp[index][can_buy] = max(
            -prices[index] + max_profit_dp[index + 1][can_sell],
            max_profit_dp[index + 1][can_buy],
        )

        max_profit_dp[index][can_sell] = max(
            prices[index] + max_profit_dp[index + 2][can_buy],
            max_profit_dp[index + 1][can_sell],
        )

    return max_profit_dp[0][can_buy]


def max_profit_tabulation_space_optimized(prices: list[int]) -> int:
    """Return the maximum stock profit with a one-day cooldown after each sale.

    Args:
        prices: Nonnegative daily stock prices in chronological order.

    Returns:
        The maximum total profit, or zero if skipping all trades is best.

    The function reads prices without modifying them.

    Approach:
        Bottom-up dynamic programming with three reusable buffers.

        1. Allocate buffers for today, tomorrow, and two days ahead.
           Each stores the best future profit for two states: free to
           buy and holding a share. The future buffers start at zero
           because they initially represent days after the last price.
        2. Work backward through the prices. When free to buy, compare
           buying with skipping. Buying subtracts today's price and
           reads tomorrow's holding profit. Skipping reads tomorrow's
           profit for the state where you can still buy.
        3. When holding a share, compare selling with continuing to
           hold. Selling adds today's price and reads the profit from
           two days ahead because the next day is the cooldown.
           Continuing to hold reads tomorrow's holding profit.
        4. Rotate the buffers after writing both results. For example,
           after computing day 4, move back to day 3. The day 4 buffer
           is now one day ahead, day 5 is two days ahead, and the old
           day 6 buffer is available to store day 3.
        5. After the final rotation, read day zero's profit for the
           state where you are free to buy.

    Time Complexity:
        O(n), where n is the number of days. Each day takes constant
        work to compute both profits and rotate the buffers.

    Space Complexity:
        O(1) auxiliary space, excluding the input. The three fixed-size
        buffers are reused throughout the loop.
    """
    # 1. Initialize the three buffers with zero profits.
    size: int = len(prices)
    next_day_max_profit_dp: list[int] = [0, 0]
    next_two_day_max_profit_dp: list[int] = [0, 0]
    curr_max_profit_dp: list[int] = [0, 0]

    can_buy: int = 1
    can_sell: int = 0

    # 2. Work backward and compare buying with skipping.
    for index in range(size - 1, -1, -1):
        curr_max_profit_dp[can_buy] = max(
            -prices[index] + next_day_max_profit_dp[can_sell],
            next_day_max_profit_dp[can_buy],
        )

        # 3. Compare selling with a cooldown against continuing to hold.
        curr_max_profit_dp[can_sell] = max(
            prices[index] + next_two_day_max_profit_dp[can_buy],
            next_day_max_profit_dp[can_sell],
        )

        # 4. Rotate the buffers for the previous day's calculation.
        next_two_day_max_profit_dp, next_day_max_profit_dp, curr_max_profit_dp = (
            next_day_max_profit_dp,
            curr_max_profit_dp,
            next_two_day_max_profit_dp,
        )

    # 5. Read the day-zero profit for the state with no share.
    return next_day_max_profit_dp[can_buy]


def solve() -> None:
    prices = [1, 2, 3, 0, 2]
    expected = 3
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
    prices = [1_000]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the last day for the maximum price difference.
    prices = [0, 1_000]
    expected = 1_000
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip all trades when prices fall.
    prices = [5, 4, 3, 2]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4, 4]
    expected = 0
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through consecutive rises.
    prices = [1, 2, 3, 4]
    expected = 3
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade at the beginning.
    prices = [2, 8, 7, 6]
    expected = 6
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the early rise to take the better trade.
    prices = [2, 5, 0, 4]
    expected = 4
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Buy again as soon as the cooldown ends.
    prices = [0, 4, 0, 0, 5]
    expected = 9
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip when selling would block the next purchase.
    prices = [1, 4, 2, 8]
    expected = 7
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    expected = 8
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Earn profit across several cooldowns.
    prices = [0, 1_000, 0] * 5
    expected = 5_000
    result = max_profit_recursion(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell early enough to buy again after the cooldown.
    prices = [1, 2, 3, 0, 2]
    expected = 3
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

    # Single day at the maximum price.
    prices = [1_000]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the final day at the maximum price difference.
    prices = [0, 1_000]
    expected = 1_000
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip all trades when prices fall.
    prices = [5, 4, 3, 2]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4, 4]
    expected = 0
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade ends early.
    prices = [2, 8, 7, 6]
    expected = 6
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    expected = 8
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the first rise to take a better trade.
    prices = [2, 5, 0, 4]
    expected = 4
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Buy again as soon as the cooldown ends.
    prices = [0, 4, 0, 0, 5]
    expected = 9
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip when selling would block the next purchase.
    prices = [1, 4, 2, 8]
    expected = 7
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeat profitable trades across 450 days.
    prices = [0, 1_000, 0] * 150
    expected = 150_000
    result = max_profit_memoization(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell early enough to buy again after the cooldown.
    prices = [1, 2, 3, 0, 2]
    expected = 3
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
    prices = [1_000]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the last day for the maximum price difference.
    prices = [0, 1_000]
    expected = 1_000
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the second-to-last day.
    prices = [0, 1_000, 0]
    expected = 1_000
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when prices fall.
    prices = [5, 4, 3, 2]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4, 4]
    expected = 0
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade ends early.
    prices = [2, 8, 7, 6]
    expected = 6
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade occurs in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    expected = 8
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the early rise to take the better trade.
    prices = [2, 5, 0, 4]
    expected = 4
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Buy again as soon as the cooldown ends.
    prices = [0, 4, 0, 0, 5]
    expected = 9
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip when selling would block the next purchase.
    prices = [1, 4, 2, 8]
    expected = 7
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeat profitable trades over the maximum number of days.
    prices = [0, 1_000, 0] * 1_666 + [0, 1_000]
    expected = 1_667_000
    result = max_profit_tabulation(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell early enough to buy again after the cooldown.
    prices = [1, 2, 3, 0, 2]
    expected = 3
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price.
    prices = [0]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price.
    prices = [1_000]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the last day.
    prices = [0, 1_000]
    expected = 1_000
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the second-to-last day.
    prices = [0, 1_000, 0]
    expected = 1_000
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip all trades when prices fall.
    prices = [5, 4, 3, 2]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4, 4]
    expected = 0
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade at the beginning.
    prices = [2, 8, 7, 6]
    expected = 6
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    expected = 8
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the first rise to take the better trade.
    prices = [2, 5, 0, 4]
    expected = 4
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Buy again as soon as the cooldown ends.
    prices = [0, 4, 0, 0, 5]
    expected = 9
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip and sell on the final day.
    prices = [1, 4, 2, 8]
    expected = 7
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeat profitable trades over 5,000 days.
    prices = [0, 1_000, 0] * 1_666 + [0, 1_000]
    expected = 1_667_000
    result = max_profit_tabulation_space_optimized(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
