"""DP 38. Best Time to Buy and Sell Stock IV

Problem Statement:
    Given daily stock prices and a transaction limit k, return the
    maximum profit from at most k transactions. Each transaction is a
    buy followed by a sell. You may hold only one share at a time and
    may sell and buy again on the same day. Skipping all trades earns 0.

Constraints (takeUforward practice version):
    1 <= len(prices) <= 1_000
    0 <= prices[i] <= 10_000
    0 <= k <= 100

Examples:
    prices = [3, 2, 6, 5, 0, 3], k = 2 -> 7
    Buy at 2 and sell at 6, then buy at 0 and sell at 3.

    prices = [1, 2, 4, 2, 5, 7, 2, 4, 9, 0], k = 3 -> 15
    The three trades earn 3, 5, and 7.

Added Practice Examples:
    prices = [0, 5], k = 0 -> 0
    The transaction limit prevents any trade.

    prices = [8, 5, 2], k = 2 -> 0
    Every later price is lower, so skipping all trades is best.

    prices = [0, 4, 0, 3, 0, 5], k = 2 -> 9
    Take the trades earning 4 and 5 and skip the middle opportunity.

Sources:
    https://www.youtube.com/watch?v=IV1dHbk5CDc
    https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock-iv
"""


def max_profit_recursion(prices: list[int], k: int) -> int:
    """Return the maximum profit from at most k stock transactions.

    Args:
        prices: Nonnegative daily prices in chronological order.
        k: Nonnegative limit on completed buy-and-sell transactions.

    Returns:
        The maximum profit, or 0 if no profitable trade is possible.

    The function reads prices without modifying them. Long inputs with
    trades available can exceed Python's default recursion limit.

    Approach:
        Exhaustive recursion.

        1. Start on day zero without a share and with k transactions
           available. Each call tracks the day, whether you can buy,
           and how many sales you can still make.
        2. Return 0 in additional profit when no days or transactions
           remain.
        3. If you can buy, compare skipping the day with paying today's
           price and moving to the next day holding a share. A buy
           leaves the transaction count unchanged.
        4. If you hold a share, compare keeping it with selling at
           today's price. A sale completes one transaction and lets
           you buy again on the next day.

    Time Complexity:
        O(2^n) in the worst case, where n is the number of days.
        Each day can branch into two recursive calls.

    Space Complexity:
        O(n) auxiliary space, excluding the input. Each recursive
        call advances one day, so the call stack grows with n.
    """
    size: int = len(prices)

    def calculate_max_profit(
        index: int, can_buy: bool, remaining_transactions: int
    ) -> int:
        # 2. Stop when there are no days or transactions left.
        if index == size or remaining_transactions == 0:
            return 0

        # 3. Compare buying today with skipping today.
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

        # 4. Compare selling today with holding the share.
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

    # 1. Start on day zero with no share and the full transaction limit.
    return calculate_max_profit(index=0, can_buy=True, remaining_transactions=k)


def max_profit_memoization(prices: list[int], k: int) -> int:
    """Return the maximum profit from at most k stock transactions.

    Args:
        prices: Nonnegative daily prices in chronological order.
        k: Nonnegative limit on completed buy-and-sell transactions.

    Returns:
        The maximum profit, or 0 if no profitable trade is possible.

    The function reads prices without modifying them. Long inputs with
    trades available can exceed Python's default recursion limit.

    Approach:
        Top-down dynamic programming (memoization).

        1. Create a cache indexed by day, whether you can buy, and the
           number of transactions remaining. Fill it with None so a
           computed profit of zero is distinguishable from an empty entry.
        2. Return zero additional profit when there are no days or
           transactions left. Otherwise, reuse a cached result if present.
        3. If you can buy, compare buying today with skipping the day.
           Buying subtracts today's price and leaves you holding a share.
           Both choices preserve the remaining count. Cache the better result.
        4. If you hold a share, compare selling today with holding it.
           Selling adds today's price and uses one transaction. Holding
           preserves the count. Cache the better result.
        5. Start the recursion on day zero without a share and with all
           k transactions available.

    Time Complexity:
        O(n * (k + 1)), where n is the number of days. Each cache
        entry is initialized once and computed at most once.

    Space Complexity:
        O(n * (k + 1)) auxiliary space, excluding the input. The cache
        uses O(n * (k + 1)) space, and the call stack uses O(n).
    """
    # 1. Allocate the cache with an empty entry for every state.
    size: int = len(prices)
    max_profit_dp: list[list[list[int | None]]] = [
        [[None] * (k + 1) for _ in range(2)] for _ in range(size + 1)
    ]

    def calculate_max_profit(
        index: int, can_buy: bool, remaining_transactions: int
    ) -> int:
        # 2. Handle base cases and reuse any cached result.
        if index == size or remaining_transactions == 0:
            return 0

        if max_profit_dp[index][can_buy][remaining_transactions] is not None:
            return max_profit_dp[index][can_buy][remaining_transactions]

        # 3. Cache the better result from buying or skipping.
        if can_buy:
            max_profit_dp[index][can_buy][remaining_transactions] = max(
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
            return max_profit_dp[index][can_buy][remaining_transactions]

        # 4. Cache the better result from selling or holding.
        max_profit_dp[index][can_buy][remaining_transactions] = max(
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

        return max_profit_dp[index][can_buy][remaining_transactions]

    # 5. Start without a share and with k transactions available.
    return calculate_max_profit(index=0, can_buy=True, remaining_transactions=k)


def max_profit_tabulation(prices: list[int], k: int) -> int:
    """Return the maximum profit from at most k stock transactions.

    Args:
        prices: Nonnegative daily prices in chronological order.
        k: Nonnegative limit on completed buy-and-sell transactions.

    Returns:
        The maximum profit, or 0 if no profitable trade is possible.

    The function reads prices without modifying them.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Create a table indexed by day, whether you can buy, and the
           number of transactions remaining. The row after the last
           day and the column for zero remaining transactions stay at
           zero because no more profit can be earned in those states.
        2. Fill the table backward so the next day's values are ready.
           For each positive remaining count, compare buying with
           skipping. Buying subtracts today's price, moves to the
           holding state, and keeps the count unchanged.
        3. For the holding state, compare selling with continuing to
           hold. Selling adds today's price, frees you to buy again,
           and reduces the count by one because it completes a trade.
        4. Return the value for day zero without a share and with all
           k transactions available.

    Time Complexity:
        O(n * (k + 1)), where n is the number of days. The function
        initializes the table and does constant work for each state.

    Space Complexity:
        O(n * (k + 1)) auxiliary space, excluding the input. The
        table holds both trading states for every day and remaining count.
    """
    # 1. Allocate the table and initialize the zero-profit base cases.
    size: int = len(prices)
    max_profit_dp: list[list[list[int]]] = [
        [[0] * (k + 1) for _ in range(2)] for _ in range(size + 1)
    ]
    can_buy: int = 1
    cannot_buy: int = 0
    # 2. Work backward and compare buying with skipping.
    for index in range(size - 1, -1, -1):
        for remaining_transactions in range(1, k + 1):
            max_profit_dp[index][can_buy][remaining_transactions] = max(
                -prices[index]
                + max_profit_dp[index + 1][cannot_buy][remaining_transactions],
                max_profit_dp[index + 1][can_buy][remaining_transactions],
            )

            # 3. Compare selling with continuing to hold.
            max_profit_dp[index][0][remaining_transactions] = max(
                prices[index]
                + max_profit_dp[index + 1][can_buy][remaining_transactions - 1],
                max_profit_dp[index + 1][cannot_buy][remaining_transactions],
            )

    # 4. Read the value for day zero with no share and k trades available.
    return max_profit_dp[0][can_buy][k]


def max_profit_tabulation_space_optimized(prices: list[int], k: int) -> int:
    """Return the maximum profit from at most k stock transactions.

    Args:
        prices: Nonnegative daily prices in chronological order.
        k: Nonnegative limit on completed buy-and-sell transactions.

    Returns:
        The maximum profit, or 0 if no profitable trade is possible.

    The function reads prices without modifying them.

    Approach:
        Bottom-up dynamic programming with two reusable day buffers.

        1. Allocate one buffer to read the next day's profits and one
           to write the current day's profits. Each has a row for when
           you can buy and a row for when you hold a share. The next-day
           buffer initially represents the day after the last price.
           Both buffers keep the zero-transactions column at zero.
        2. Work backward through the prices. For each positive
           remaining count, compare buying with skipping when you
           have no share. Buying subtracts today's price and keeps
           the remaining count the same.
        3. If you hold a share, compare selling today with holding it.
           Selling adds today's price and uses one transaction. Both
           trading states read their future profits from the next-day
           buffer.
        4. Swap the buffers once the current day is filled. For example,
           when you move from day 4 to day 3, day 4 becomes the next
           day. The old next-day buffer is available to store day 3.
        5. After the last swap, read the day-zero profit for the state
           with no share and k transactions available.

    Time Complexity:
        O(n * (k + 1)), where n is the number of days. The loop visits
        each day and does constant work per positive transaction count.

    Space Complexity:
        O(k + 1) auxiliary space, excluding the input. The two buffers
        store both trading states for each remaining transaction count.
    """
    # 1. Allocate separate buffers for next-day reads and current-day writes.
    size: int = len(prices)
    next_day_max_profit_dp: list[list[int]] = [[0] * (k + 1) for _ in range(2)]
    curr_day_max_profit_dp: list[list[int]] = [[0] * (k + 1) for _ in range(2)]

    can_buy: int = 1
    cannot_buy: int = 0
    # 2. Work backward and compare buying with skipping.
    for index in range(size - 1, -1, -1):
        for remaining_transactions in range(1, k + 1):
            curr_day_max_profit_dp[can_buy][remaining_transactions] = max(
                -prices[index]
                + next_day_max_profit_dp[cannot_buy][remaining_transactions],
                next_day_max_profit_dp[can_buy][remaining_transactions],
            )

            # 3. Compare selling with continuing to hold.
            curr_day_max_profit_dp[cannot_buy][remaining_transactions] = max(
                prices[index]
                + next_day_max_profit_dp[can_buy][remaining_transactions - 1],
                next_day_max_profit_dp[cannot_buy][remaining_transactions],
            )
        # 4. Make today's results available to the previous day.
        next_day_max_profit_dp, curr_day_max_profit_dp = (
            curr_day_max_profit_dp,
            next_day_max_profit_dp,
        )

    # 5. Read the day-zero profit with the full transaction limit.
    return next_day_max_profit_dp[can_buy][k]


def solve() -> None:
    prices = [3, 2, 6, 5, 0, 3]
    k = 2
    expected = 7
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Three trades can beat the Stock III limit.
    prices = [1, 2, 4, 2, 5, 7, 2, 4, 9, 0]
    k = 3
    expected = 15
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single day cannot produce profit at the maximum trade limit.
    prices = [10_000]
    k = 100
    expected = 0
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Zero trades are allowed on a maximum-length input with profitable rises.
    prices = [0, 10_000] * 500
    k = 0
    expected = 0
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single trade earns the maximum price difference.
    prices = [0, 10_000]
    k = 1
    expected = 10_000
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Falling prices make skipping every trade optimal.
    prices = [8, 5, 2]
    k = 2
    expected = 0
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices earn zero even when the limit equals the number of days.
    prices = [3, 3, 3]
    k = 3
    expected = 0
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # With one trade, hold through an early dip and sell on the last day.
    prices = [1, 4, 2, 8]
    k = 1
    expected = 7
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # With two trades, use the first and last opportunities.
    prices = [0, 4, 0, 3, 0, 5]
    k = 2
    expected = 9
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A limit larger than the number of days allows every profitable rise.
    prices = [0, 4, 0, 3, 0, 5]
    k = 100
    expected = 12
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated lows and highs surround the best trade in the middle.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    k = 1
    expected = 8
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use all eight allowed trades on a manageable recursive input.
    prices = [0, 10_000] * 8
    k = 8
    expected = 80_000
    result = max_profit_recursion(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pick the best two of three profitable trades.
    prices = [0, 4, 0, 3, 0, 5]
    k = 2
    expected = 9
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Three transactions are better than two.
    prices = [1, 2, 4, 2, 5, 7, 2, 4, 9, 0]
    k = 3
    expected = 15
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single day at the minimum price cannot earn a profit.
    prices = [0]
    k = 1
    expected = 0
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single day at the maximum price cannot earn a profit.
    prices = [10_000]
    k = 100
    expected = 0
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A zero limit stops immediately on the maximum-length input.
    prices = [0, 10_000] * 500
    k = 0
    expected = 0
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Falling prices make skipping every trade optimal.
    prices = [8, 5, 2]
    k = 2
    expected = 0
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices earn zero when the limit equals the number of days.
    prices = [3, 3, 3]
    k = 3
    expected = 0
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One trade can earn the maximum price difference.
    prices = [0, 10_000]
    k = 1
    expected = 10_000
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best one-trade profit comes from holding until the last day.
    prices = [1, 4, 2, 8]
    k = 1
    expected = 7
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Holding across repeated lows must preserve the two-trade limit.
    prices = [0, 5, 0, 0, 4, 0, 3]
    k = 2
    expected = 9
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade occurs in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    k = 1
    expected = 8
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A limit larger than the number of days permits every profitable rise.
    prices = [0, 4, 0, 3, 0, 5]
    k = 100
    expected = 12
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use all 100 allowed trades across 400 days.
    prices = [0, 10_000] * 200
    k = 100
    expected = 1_000_000
    result = max_profit_memoization(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pick the best two of three profitable trades.
    prices = [0, 4, 0, 3, 0, 5]
    k = 2
    expected = 9
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two profitable trades from the original example.
    prices = [3, 2, 6, 5, 0, 3]
    k = 2
    expected = 7
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Three trades beat the Stock III limit.
    prices = [1, 2, 4, 2, 5, 7, 2, 4, 9, 0]
    k = 3
    expected = 15
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Zero allowed transactions on rising prices.
    prices = [0, 10_000]
    k = 0
    expected = 0
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single day at the minimum price.
    prices = [0]
    k = 1
    expected = 0
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single day at the maximum price and limit.
    prices = [10_000]
    k = 100
    expected = 0
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Falling prices make skipping every trade optimal.
    prices = [8, 5, 2]
    k = 2
    expected = 0
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices with a limit equal to the number of days.
    prices = [3, 3, 3]
    k = 3
    expected = 0
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade ends early, before prices fall.
    prices = [0, 10_000, 5, 1]
    k = 1
    expected = 10_000
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip and sell on the last day.
    prices = [1, 4, 2, 8]
    k = 1
    expected = 7
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade occurs in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    k = 1
    expected = 8
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Preserve the two-trade limit when holding across repeated lows.
    prices = [0, 5, 0, 0, 4, 0, 3]
    k = 2
    expected = 9
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A limit larger than the number of days permits every profitable rise.
    prices = [0, 4, 0, 3, 0, 5]
    k = 100
    expected = 12
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Enforce the maximum trade limit across 1,000 days.
    prices = [0, 10_000] * 500
    k = 100
    expected = 1_000_000
    result = max_profit_tabulation(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pick the best two of three profitable trades.
    prices = [0, 4, 0, 3, 0, 5]
    k = 2
    expected = 9
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two profitable trades from the original example.
    prices = [3, 2, 6, 5, 0, 3]
    k = 2
    expected = 7
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Three trades beat the Stock III limit.
    prices = [1, 2, 4, 2, 5, 7, 2, 4, 9, 0]
    k = 3
    expected = 15
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Zero allowed transactions on rising prices.
    prices = [0, 10_000]
    k = 0
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single day at the minimum price.
    prices = [0]
    k = 1
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single day at the maximum price and limit.
    prices = [10_000]
    k = 100
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Falling prices make skipping every trade optimal.
    prices = [8, 5, 2]
    k = 2
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Flat prices with a limit equal to the number of days.
    prices = [3, 3, 3]
    k = 3
    expected = 0
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade ends early, before prices fall.
    prices = [0, 10_000, 5, 1]
    k = 1
    expected = 10_000
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Hold through a dip and sell on the last day.
    prices = [1, 4, 2, 8]
    k = 1
    expected = 7
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best trade occurs in the middle among repeated prices.
    prices = [6, 6, 1, 1, 9, 9, 2, 2]
    k = 1
    expected = 8
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Preserve the two-trade limit when holding across repeated lows.
    prices = [0, 5, 0, 0, 4, 0, 3]
    k = 2
    expected = 9
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A limit larger than the number of days permits every profitable rise.
    prices = [0, 4, 0, 3, 0, 5]
    k = 100
    expected = 12
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Enforce the maximum trade limit across 1,000 days.
    prices = [0, 10_000] * 500
    k = 100
    expected = 1_000_000
    result = max_profit_tabulation_space_optimized(prices, k)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
