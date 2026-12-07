"""DP 35. Best Time to Buy and Sell Stock

Problem Statement:
    Given a list of daily stock prices, return the largest profit from at
    most one purchase and one sale. If you buy, you must sell on a later
    day. Return 0 if no trade would earn a profit.

Constraints (takeUforward practice version):
    1 <= len(prices) <= 100_000
    0 <= prices[i] <= 1_000_000

Original Examples:
    1. Input: prices = [7, 1, 5, 3, 6, 4]
       Output: 5
       Buy at 1 and sell later at 6.

    2. Input: prices = [7, 6, 4, 3, 1]
       Output: 0
       Every possible sale price is lower than its purchase price.

Added Practice Examples:
    1. Input: prices = [4]
       Output: 0
       One day does not give you a later day to sell.

    2. Input: prices = [3, 3, 3]
       Output: 0
       Equal prices offer no profit.

    3. Input: prices = [5, 1, 6, 0, 2]
       Output: 5
       Buying at 1 and selling at 6 earns more than buying at 0 and selling at 2.

Sources:
    https://www.youtube.com/watch?v=excAOvwF_Wk
    https://takeuforward.org/blogs/data-structure-and-algorithm/best-time-to-buy-and-sell-stock
    https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock
"""


def max_profit(prices: list[int]) -> int:
    """Return the largest profit from one purchase and a later sale.

    Args:
        prices: A nonempty list of daily stock prices in chronological order.

    Returns:
        The maximum profit, or 0 if no profitable trade is possible.

    The function reads prices without modifying the list.

    Approach:
        One-pass greedy algorithm with a running minimum

        1. Use the first day's price as the cheapest purchase so far.
           Start the best profit at 0 because trading is optional.
        2. Treat each later day as a possible selling day. Subtract the
           cheapest earlier price from today's price and update the best
           profit if this trade earns more.
        3. Compare today's price with the running minimum. If today is
           cheaper, use it as the purchase price for future selling days.
        4. Return the best profit. It stays at 0 when there is only one
           day or when every possible trade earns zero or loses money.

    Time Complexity:
        O(n), where n is the number of prices. The loop visits each day
        after the first once and does constant work per day.

    Space Complexity:
        O(1) auxiliary space, excluding the input. The function tracks
        only the list length, loop index, minimum price, and best profit.
    """
    # 1. Record the first purchase price and start with zero profit.
    size: int = len(prices)
    min_price: int = prices[0]
    profit: int = 0

    for index in range(1, size):
        # 2. Compare today's sale price with the cheapest earlier purchase.
        profit = max(profit, prices[index] - min_price)
        # 3. Include today's price when considering future trades.
        min_price = min(min_price, prices[index])

    # 4. Return the best profit found.
    return profit


def solve() -> None:
    prices = [7, 1, 5, 3, 6, 4]
    expected = 5
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [3, 8, 1, 4, 6, 2]
    expected = 5
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [7, 6, 4, 3, 1]
    expected = 0
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [0]
    expected = 0
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [3, 3, 3]
    expected = 0
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [1, 2, 3, 4]
    expected = 3
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [5, 1, 6, 0, 2]
    expected = 5
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [1_000_000, 0]
    expected = 0
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    prices = [7] + [0] * 99_998 + [1_000_000]
    expected = 1_000_000
    result = max_profit(prices)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
