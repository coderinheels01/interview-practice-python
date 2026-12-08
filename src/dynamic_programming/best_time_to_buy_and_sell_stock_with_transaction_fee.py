"""DP 40. Best Time to Buy and Sell Stock with Transaction Fee

Problem Statement:
    Given daily stock prices and a fixed transaction fee, return the
    maximum total profit after fees. You may make any number of trades
    and hold at most one share at a time. Each trade consists of buying
    one share and later selling it. Pay the fee once, when you sell.
    Return 0 if skipping all trades is best.

Constraints (takeUforward practice version):
    1 <= len(prices) <= 100_000
    0 <= prices[i] <= 10_000
    0 <= fee <= 10_000

Original Examples:
    1. Input: prices = [1, 3, 4, 0, 2], fee = 1
       Output: 3
       Buy at 1 and sell at 4 for a net profit of 2. Buy at 0
       and sell at 2 for another 1.

    2. Input: prices = [1, 3, 2, 8, 4, 9], fee = 2
       Output: 8
       Buy at 1 and sell at 8 for a net profit of 5. Buy at 4
       and sell at 9 for another 3.

Added Practice Examples:
    1. Input: prices = [0, 3, 0, 5], fee = 0
       Output: 8
       Take both rises for profits of 3 and 5.

    2. Input: prices = [1, 4, 2, 5], fee = 4
       Output: 0
       The largest price increase equals the fee, so no trade
       earns a positive profit.

    3. Input: prices = [1, 4, 3, 6], fee = 2
       Output: 3
       Hold through the dip and sell at 6 to pay the fee only once.

Sources:
    https://www.youtube.com/watch?v=k4eK-vEmnKg
    https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock-with-cooldown-and-transaction-fees
"""


def max_profit_recursion(prices: list[int], fee: int) -> int:
    """Return the maximum stock profit after paying a fee for each sale.

    Args:
        prices: Nonnegative daily stock prices in chronological order.
        fee: Nonnegative amount charged for each completed trade.

    Returns:
        The maximum total profit, or zero if skipping all trades is best.

    The function reads prices without modifying them. Long inputs can
    exceed Python's default recursion limit.

    Approach:
        Exhaustive recursion.

        1. Start on day zero without a share. Each call tracks the day
           and whether you are free to buy.
        2. Return zero additional profit when there are no days left.
        3. If you can buy, compare buying with skipping. Buying pays
           today's price and leaves you holding a share the next day.
           Skipping leaves you free to buy the next day.
        4. If you hold a share, compare selling with continuing to hold.
           Selling adds today's price minus the fee and leaves you free
           to buy the next day. For example, selling at 5 with a fee of 2
           adds 3. The purchase price was already subtracted when buying.
           Holding moves to the next day with the share and pays no fee.

    Time Complexity:
        O(2^n), where n is the number of days. Each day leads to two
        recursive choices, and each call advances one day.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The recursion stack
        grows by one call per day.
    """
    size: int = len(prices)

    def calculate_max_profit(index: int, can_buy: bool) -> int:
        # 2. Stop when there are no trading days left.
        if index == size:
            return 0

        # 3. Compare buying today with skipping today.
        if can_buy:
            buy_today: int = -prices[index] + calculate_max_profit(
                index=index + 1, can_buy=False
            )
            skip_today: int = calculate_max_profit(index=index + 1, can_buy=True)
            return max(buy_today, skip_today)

        # 4. Compare selling and paying the fee with continuing to hold.
        sell_today: int = (prices[index] - fee) + calculate_max_profit(
            index=index + 1, can_buy=True
        )
        hold_today: int = calculate_max_profit(index=index + 1, can_buy=False)
        return max(sell_today, hold_today)

    # 1. Start on day zero without a share.
    return calculate_max_profit(index=0, can_buy=True)


def max_profit_memoization(prices: list[int], fee: int) -> int:
    """Return the maximum stock profit after paying a fee for each sale.

    Args:
        prices: Nonnegative daily stock prices in chronological order.
        fee: Nonnegative amount charged for each completed trade.

    Returns:
        The maximum total profit, or zero if skipping all trades is best.

    The function reads prices without modifying them. Long inputs can
    exceed Python's default recursion limit.

    Approach:
        Top-down dynamic programming (memoization).

        1. Create a cache indexed by day and whether you can buy.
           Initialize each entry to None so a cached profit of zero
           can be distinguished from a state that has yet to be computed.
        2. Return zero additional profit when there are no days left.
           Otherwise, reuse the cached result for this day and state
           if one is available.
        3. If you can buy, compare paying today's price with skipping.
           Both choices advance one day. Buying leaves you holding a
           share, while skipping leaves you free to buy. Cache the better
           result.
        4. If you hold a share, compare selling with continuing to hold.
           Selling adds today's price minus the fee and lets you buy
           again the next day. Holding carries the share forward without
           a fee. Cache the better result.
        5. Start on day zero without a share and return the best profit.

    Time Complexity:
        O(n), where n is the number of days. Each day has two states.
        Each state is computed once and reused on later visits.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The cache and the
        recursion stack both grow with the number of days.
    """
    # 1. Allocate the cache for both trading states.
    size: int = len(prices)
    max_profit_dp: list[list[int | None]] = [[None, None] for _ in range(size + 1)]

    def calculate_max_profit(index: int, can_buy: bool) -> int:
        # 2. Stop at the end or reuse the cached profit.
        if index == size:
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

        # 4. Cache the better result from selling or holding.
        sell_today: int = (prices[index] - fee) + calculate_max_profit(
            index=index + 1, can_buy=True
        )
        hold_today: int = calculate_max_profit(index=index + 1, can_buy=False)
        max_profit_dp[index][can_buy] = max(sell_today, hold_today)
        return max_profit_dp[index][can_buy]

    # 5. Start on day zero without a share.
    return calculate_max_profit(index=0, can_buy=True)


def max_profit_tabulation(prices: list[int], fee: int) -> int:
    """Return the maximum stock profit after paying a fee for each sale.

    Args:
        prices: Nonnegative daily stock prices in chronological order.
        fee: Nonnegative amount charged for each completed trade.

    Returns:
        The maximum total profit, or zero if skipping all trades is best.

    The function reads prices without modifying them.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Create a table with two profit values per day: one when
           you can buy and one when you already hold a share. The
           row after the last day stays at zero because there are no
           trading days left.
        2. Work backward so tomorrow's profits are available. When you
           can buy, compare paying today's price and holding tomorrow
           with skipping today and staying free to buy.
        3. When you hold a share, compare selling with continuing to
           hold. Selling adds today's price minus the fee and leaves
           you free to buy tomorrow. Holding carries the share forward
           without a fee.
        4. Return the profit for day zero when you are free to buy.

    Time Complexity:
        O(n), where n is the number of days. The loop computes both
        states with constant work per day.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The table stores
        both states for each day and one extra base-case row.
    """
    # 1. Allocate the table with a zero-profit row after the final day.
    size: int = len(prices)
    max_profit_dp: list[list[int]] = [[0, 0] for _ in range(size + 1)]
    can_buy: int = 1
    can_sell: int = 0

    # 2. Work backward and compare buying with skipping.
    for index in range(size - 1, -1, -1):
        buy_today: int = -prices[index] + max_profit_dp[index + 1][can_sell]
        skip_today: int = max_profit_dp[index + 1][can_buy]
        max_profit_dp[index][can_buy] = max(buy_today, skip_today)

        # 3. Compare selling after the fee with continuing to hold.
        sell_today: int = prices[index] - fee + max_profit_dp[index + 1][can_buy]
        hold_today: int = max_profit_dp[index + 1][can_sell]
        max_profit_dp[index][can_sell] = max(sell_today, hold_today)

    # 4. Read the day-zero profit with no share.
    return max_profit_dp[0][can_buy]


def max_profit_tabulation_space_optimized(prices: list[int], fee: int) -> int:
    """Return the maximum stock profit after paying a fee for each sale.

    Args:
        prices: Nonnegative daily stock prices in chronological order.
        fee: Nonnegative amount charged for each completed trade.

    Returns:
        The maximum total profit, or zero if skipping all trades is best.

    The function reads prices without modifying them.

    Approach:
        Bottom-up dynamic programming with two reusable buffers.

        1. Allocate separate buffers for today's profits and tomorrow's
           profits. Each has one entry for when you can buy and one for
           when you hold a share. Tomorrow's profits start at zero because
           the first iteration is on the last trading day.
        2. Work backward. When you can buy, compare paying today's price
           and holding tomorrow with skipping and staying free to buy.
           Read both future profits from tomorrow's buffer.
        3. When you hold a share, compare selling with continuing to hold.
           Selling adds today's price minus the fee and lets you buy
           tomorrow. Holding keeps the share for tomorrow without a fee.
        4. Swap the buffers after computing both entries. For example,
           once day 4 is computed, its results become tomorrow's profits
           for day 3. Reuse the old tomorrow buffer to write day 3.
        5. After the final swap, read day zero's profit for the state
           where you are free to buy.

    Time Complexity:
        O(n), where n is the number of days. Each day takes constant
        work to compute the two profits and swap the buffers.

    Space Complexity:
        O(1) auxiliary space, excluding the input. The two fixed-size
        buffers are reused on every iteration.
    """
    # 1. Initialize separate buffers for today's and tomorrow's profits.
    size: int = len(prices)
    next_day_max_profit_dp: list[int] = [0, 0]
    curr_max_profit_dp: list[int] = [0, 0]
    can_buy: int = 1
    can_sell: int = 0

    # 2. Work backward and compare buying with skipping.
    for index in range(size - 1, -1, -1):
        buy_today: int = -prices[index] + next_day_max_profit_dp[can_sell]
        skip_today: int = next_day_max_profit_dp[can_buy]
        curr_max_profit_dp[can_buy] = max(buy_today, skip_today)

        # 3. Compare selling and paying the fee with holding.
        sell_today: int = prices[index] - fee + next_day_max_profit_dp[can_buy]
        hold_today: int = next_day_max_profit_dp[can_sell]
        curr_max_profit_dp[can_sell] = max(sell_today, hold_today)

        # 4. Swap the buffers so the preceding day can read today's results.
        next_day_max_profit_dp, curr_max_profit_dp = (
            curr_max_profit_dp,
            next_day_max_profit_dp,
        )

    # 5. Read the day-zero profit with no share.
    return next_day_max_profit_dp[can_buy]


def solve() -> None:
    prices = [1, 3, 4, 0, 2]
    fee = 1
    expected = 3
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take two profitable trades from the second original example.
    prices = [1, 3, 2, 8, 4, 9]
    fee = 2
    expected = 8
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price and fee.
    prices = [0]
    fee = 0
    expected = 0
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price and fee.
    prices = [10_000]
    fee = 10_000
    expected = 0
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take both rises when the fee is zero.
    prices = [0, 3, 0, 5]
    fee = 0
    expected = 8
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The maximum fee cancels the largest possible price gain.
    prices = [0, 10_000]
    fee = 10_000
    expected = 0
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the last day when the rise exceeds the fee by one.
    prices = [0, 10_000]
    fee = 9_999
    expected = 1
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when the fee exceeds the price gain.
    prices = [1, 3]
    fee = 3
    expected = 0
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when prices fall.
    prices = [8, 5, 2]
    fee = 1
    expected = 0
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4]
    fee = 0
    expected = 0
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade at the beginning.
    prices = [2, 8, 7, 6]
    fee = 2
    expected = 4
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    fee = 2
    expected = 6
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip to pay the fee only once.
    prices = [1, 4, 3, 6]
    fee = 2
    expected = 3
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pay the fee on each profitable sale.
    prices = [0, 10_000] * 8
    fee = 1
    expected = 79_992
    result = max_profit_recursion(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pay the fee once on each of two profitable trades.
    prices = [1, 3, 4, 0, 2]
    fee = 1
    expected = 3
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take two profitable trades from the second original example.
    prices = [1, 3, 2, 8, 4, 9]
    fee = 2
    expected = 8
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price and fee.
    prices = [0]
    fee = 0
    expected = 0
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price and fee.
    prices = [10_000]
    fee = 10_000
    expected = 0
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take both rises when the fee is zero.
    prices = [0, 3, 0, 5]
    fee = 0
    expected = 8
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The maximum fee cancels the largest possible price gain.
    prices = [0, 10_000]
    fee = 10_000
    expected = 0
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the last day when the rise exceeds the fee by one.
    prices = [0, 10_000]
    fee = 9_999
    expected = 1
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when the fee exceeds the price gain.
    prices = [1, 3]
    fee = 3
    expected = 0
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when prices fall.
    prices = [8, 5, 2]
    fee = 1
    expected = 0
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4]
    fee = 0
    expected = 0
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade at the beginning.
    prices = [2, 8, 7, 6]
    fee = 2
    expected = 4
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    fee = 2
    expected = 6
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip to pay the fee only once.
    prices = [1, 4, 3, 6]
    fee = 2
    expected = 3
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pay the fee on each profitable sale across 450 days.
    prices = [0, 10_000] * 225
    fee = 1
    expected = 2_249_775
    result = max_profit_memoization(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pay the fee once on each of two profitable trades.
    prices = [1, 3, 4, 0, 2]
    fee = 1
    expected = 3
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take two profitable trades from the second original example.
    prices = [1, 3, 2, 8, 4, 9]
    fee = 2
    expected = 8
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price and fee.
    prices = [0]
    fee = 0
    expected = 0
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price and fee.
    prices = [10_000]
    fee = 10_000
    expected = 0
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take both rises when the fee is zero.
    prices = [0, 3, 0, 5]
    fee = 0
    expected = 8
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The maximum fee cancels the largest possible price gain.
    prices = [0, 10_000]
    fee = 10_000
    expected = 0
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the last day when the rise exceeds the fee by one.
    prices = [0, 10_000]
    fee = 9_999
    expected = 1
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when the fee exceeds the price gain.
    prices = [1, 3]
    fee = 3
    expected = 0
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when prices fall.
    prices = [8, 5, 2]
    fee = 1
    expected = 0
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4]
    fee = 0
    expected = 0
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade at the beginning.
    prices = [2, 8, 7, 6]
    fee = 2
    expected = 4
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    fee = 2
    expected = 6
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip to pay the fee only once.
    prices = [1, 4, 3, 6]
    fee = 2
    expected = 3
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pay the fee on each profitable sale across 100,000 days.
    prices = [0, 10_000] * 50_000
    fee = 1
    expected = 499_950_000
    result = max_profit_tabulation(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pay the fee once on each of two profitable trades.
    prices = [1, 3, 4, 0, 2]
    fee = 1
    expected = 3
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take two profitable trades from the second original example.
    prices = [1, 3, 2, 8, 4, 9]
    fee = 2
    expected = 8
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the minimum price and fee.
    prices = [0]
    fee = 0
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One day at the maximum price and fee.
    prices = [10_000]
    fee = 10_000
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take both rises when the fee is zero.
    prices = [0, 3, 0, 5]
    fee = 0
    expected = 8
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The maximum fee cancels the largest possible price gain.
    prices = [0, 10_000]
    fee = 10_000
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Sell on the last day when the rise exceeds the fee by one.
    prices = [0, 10_000]
    fee = 9_999
    expected = 1
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when the fee exceeds the price gain.
    prices = [1, 3]
    fee = 3
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip every trade when prices fall.
    prices = [8, 5, 2]
    fee = 1
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices offer no profit.
    prices = [4, 4, 4]
    fee = 0
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade at the beginning.
    prices = [2, 8, 7, 6]
    fee = 2
    expected = 4
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the best trade in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    fee = 2
    expected = 6
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip to pay the fee only once.
    prices = [1, 4, 3, 6]
    fee = 2
    expected = 3
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pay the fee on each profitable sale across 100,000 days.
    prices = [0, 10_000] * 50_000
    fee = 1
    expected = 499_950_000
    result = max_profit_tabulation_space_optimized(prices, fee)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
