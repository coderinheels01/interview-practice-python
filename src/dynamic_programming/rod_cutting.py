"""Rod Cutting

Problem Statement:
    You have a rod of integer length n and a list prices containing n prices.
    prices[i] is the selling price of a piece of length i + 1. For example,
    prices[0] is the price of length 1, not length 0.

    Cut the rod into pieces of positive integer lengths to maximize the total
    selling price. The piece lengths must sum to exactly n: use the entire
    rod. You may also leave the rod uncut and sell it as one piece.
    You may use the same piece length repeatedly if enough rod remains.
    Cuts have no cost and do not remove any material.

    Return the maximum total selling price, rather than the chosen cuts or
    the number of ways to cut the rod.

Input Assumptions:
    n is a positive integer and len(prices) == n.
    Each price is a positive integer. Prices need not be sorted.

Sample (added for practice):
    prices = [2, 5, 7, 8, 10]
    n = 5
    Output: 12
    Cut into lengths 2 and 3: prices[1] + prices[2] = 5 + 7 = 12.
    Lengths 1, 2, and 2 also give 2 + 5 + 5 = 12. No valid cutting
    gives more than 12; selling the rod uncut would give only 10.

Additional Examples (added for practice):
    1. Keeping the rod uncut is best:
        prices = [1, 3, 4, 12]
        n = 4
        Output: 12
        Sell the whole length-4 rod for prices[3] = 12.
        Every division into shorter pieces earns less.

    2. Repeating the same short length is best:
        prices = [3, 5, 7, 8]
        n = 4
        Output: 12
        Four length-1 pieces earn 3 + 3 + 3 + 3 = 12,
        which is better than selling the whole rod for 8.

    3. Reusing a length greater than one:
        prices = [1, 6, 7, 8, 9, 10]
        n = 6
        Output: 18
        Three length-2 pieces use the entire rod and earn 6 + 6 + 6 = 18.

    4. A rod with only one unit of length:
        prices = [7]
        n = 1
        Output: 7
        No cut is possible; sell the only piece for 7.

Sources:
    https://www.youtube.com/watch?v=mO8XpGoJwuo
    https://takeuforward.org/data-structure/rod-cutting-problem-dp-24
    Examples above are added for practice; they are not video transcriptions.
"""


def rod_cutting_recursion(prices: list[int], rod_length: int) -> int:
    """Return the maximum selling price for the entire rod.

    Parameters:
        prices: Positive integer prices for lengths 1 through rod_length.
            prices[i] is the price of a piece of length i + 1.
        rod_length: Positive integer original length; must equal len(prices).

    Returns:
        The greatest total price from pieces whose lengths sum exactly to
        rod_length. Lengths can be reused, and leaving the rod uncut is
        allowed. Cuts cost nothing and remove no material.
        The prices list is not modified.

    Approach:
        Recursive Include/Exclude (Pick/Not Pick) Enumeration.

        1. Start at the last price with the full rod length. Each recursive
           call finds the best price for remaining_rod_length using piece
           lengths 1 through index + 1. Indexes start at 0, so the piece
           length at index is always index + 1.
        2. At index 0, only length-1 pieces remain. Every integer remaining
           length can be filled exactly using that many length-1 pieces.
           Return remaining_rod_length * prices[index]. For remaining length
           3 and a length-1 price of 2, three pieces earn 6. No divisibility
           check is needed because every integer is divisible by 1. A
           remaining length of zero needs zero pieces and earns 0.
        3. Calculate not_take by moving to index - 1 with the remaining
           length unchanged. This excludes the current piece length and
           finds the best price using only shorter lengths.
        4. Start take at 0. If the piece fits, add prices[index] and recurse
           with index + 1 subtracted from the remaining length. Keep the
           same index because the same piece length can be used again.
           For a length-2 piece and remaining length 5, taking one leaves
           length 3, where another length-2 piece can still be chosen.
        5. Return max(not_take, take): choose the more valuable alternative
           rather than adding the two alternatives together. The length-1
           base case ensures every chosen branch can use the whole rod.
           For prices [2, 5, 7, 8, 10] and length 5, lengths 2 and 3 give
           5 + 7 = 12; lengths 1, 2, and 2 give the same maximum price.

    Time Complexity:
        O(2 ** (2 * rod_length)) is a loose upper bound. Each call branches
        up to twice, and every branch reduces the index or remaining length.
        Repeated subproblems are recomputed.

    Space Complexity:
        O(rod_length) for the recursive call stack, excluding the input.
        Each call reduces the index or remaining length, limiting stack depth.
        Large inputs can exceed Python's default recursion depth.
    """

    def cut_rod(index: int, remaining_rod_length: int) -> int:
        # Step 2: Index 0 means length 1, which divides every remaining length.
        # Cut the remainder into length-1 pieces; no divisibility check is needed.
        if index == 0:
            return remaining_rod_length * prices[index]

        # Step 3: Exclude the current piece length.
        not_take: int = cut_rod(
            index=index - 1, remaining_rod_length=remaining_rod_length
        )
        # Step 4: Take one piece if it fits, keeping this length available.
        take: int = 0
        if (index + 1) <= remaining_rod_length:
            take = prices[index] + cut_rod(
                index=index, remaining_rod_length=remaining_rod_length - (index + 1)
            )

        # Step 5: Choose the greater selling price.
        return max(not_take, take)

    # Step 1: Begin with every piece length and the full rod.
    return cut_rod(index=len(prices) - 1, remaining_rod_length=rod_length)


def rod_cutting_memoization(prices: list[int], rod_length: int) -> int:
    """Return the maximum selling price for the entire rod using saved results.

    Parameters:
        prices: Positive integer prices for lengths 1 through rod_length.
            prices[i] is the price of a piece of length i + 1.
        rod_length: Positive integer original length; must equal len(prices).

    Returns:
        The greatest total price from pieces whose lengths sum exactly to
        rod_length. Piece lengths may be reused; leaving the rod uncut is
        allowed. Cuts cost nothing and remove no material.
        The prices list is not modified.

    Approach:
        Top-Down Dynamic Programming (Memoization).

        1. Create max_price_dp with one row per available piece length and
           columns for remaining lengths 0 through rod_length. A cell at
           [index][remaining_rod_length] stores the best price using lengths
           1 through index + 1 to fill that remainder exactly. Initialize
           cells to -1 to mean uncomputed; 0 is a valid computed answer.
        2. Begin recursion at the last index with the full rod length.
           Each call solves the state described by its index and remainder.
        3. At index 0, only length-1 pieces remain. Every integer remaining
           length can be filled using that many length-1 pieces, so store
           and return remaining_rod_length * prices[index]. No divisibility
           check is needed: every integer is divisible by 1. For remainder
           3 and price 2, three length-1 pieces earn 6. Remainder 0 earns 0.
        4. For other indexes, return the saved value when it is not -1.
           The same available lengths and remainder always give the same
           best price, so previously calculated answers can be reused.
        5. Calculate not_take by moving to index - 1 with the same remainder.
           This excludes the current piece length and uses shorter lengths.
        6. Start take at 0. If length index + 1 fits, add prices[index] and
           recurse with that length subtracted from the remainder. Keep
           the same index because another piece of this length is allowed.
           For length 2 and remainder 5, taking one leaves length 3, where
           another length-2 piece can still be chosen.
        7. Store and return max(not_take, take). These are alternative cuts,
           so compare their prices instead of adding the alternatives.
           For prices [2, 5, 7, 8, 10] and length 5, lengths 2 and 3 earn
           5 + 7 = 12. The length-1 base case ensures the entire rod is used.

    Time Complexity:
        O(rod_length ** 2). There are rod_length rows and rod_length + 1
        columns; initializing the table and computing each state takes
        constant work per cell apart from calls whose answers are saved.

    Space Complexity:
        O(rod_length ** 2) for max_price_dp, plus O(rod_length) for the
        recursive stack, excluding the input. Large rods can exceed
        Python's default recursion depth.
    """
    # Step 1: Allocate a table of uncomputed maximum prices.
    size: int = len(prices)
    max_price_dp: list[list[int]] = [[-1] * (rod_length + 1) for _ in range(size)]

    def cut_rod(index: int, remaining_rod_length: int) -> int:
        # Step 3: Length 1 always fills the remainder; no divisibility check needed.
        if index == 0:
            max_price_dp[index][remaining_rod_length] = (
                remaining_rod_length * prices[index]
            )
            return max_price_dp[index][remaining_rod_length]

        # Step 4: Reuse the answer if this state has already been solved.
        if max_price_dp[index][remaining_rod_length] != -1:
            return max_price_dp[index][remaining_rod_length]

        # Step 5: Exclude the current piece length.
        not_take: int = cut_rod(
            index=index - 1, remaining_rod_length=remaining_rod_length
        )

        # Step 6: Take one piece if it fits, keeping this length available.
        take: int = 0
        if (index + 1) <= remaining_rod_length:
            take = prices[index] + cut_rod(
                index=index, remaining_rod_length=remaining_rod_length - (index + 1)
            )

        # Step 7: Save and return the better selling price.
        max_price_dp[index][remaining_rod_length] = max(not_take, take)

        return max_price_dp[index][remaining_rod_length]

    # Step 2: Start with every available length and the entire rod.
    return cut_rod(index=size - 1, remaining_rod_length=rod_length)


def rod_cutting_tabulation(prices: list[int], rod_length: int) -> int:
    """Return the maximum selling price for the entire rod using a table.

    Parameters:
        prices: Positive integer prices for lengths 1 through rod_length.
            prices[i] is the price of a piece of length i + 1.
        rod_length: Positive integer original length; must equal len(prices).

    Returns:
        The greatest total price from pieces whose lengths sum exactly to
        rod_length. Piece lengths can be reused, and selling the rod uncut
        is allowed. Cuts cost nothing and remove no material.
        The prices list is not modified.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation).

        1. Create max_price_dp with one row per available piece length and
           columns for lengths 0 through rod_length. A cell at
           [index][remaining_rod_length] stores the best price for filling
           that length exactly using pieces of lengths 1 through index + 1.
           Initialize cells to 0; a rod of length zero earns nothing.
        2. Fill the first row using only length-1 pieces. Every integer
           remaining length can be filled with that many length-1 pieces,
           so its value is remaining_rod_length * prices[0]. For remaining
           length 3 and price 2, three pieces earn 6. No divisibility check
           is needed because every integer is divisible by 1.
        3. Process each later piece length and each remaining length in
           increasing order. Smaller lengths in the current row are ready
           before larger lengths need them. Indexes start at 0, so the
           current piece length is index + 1.
        4. Set not_take to the previous row at the same remaining length.
           This excludes the current piece length and uses shorter pieces.
        5. Start take at 0. If the current piece fits, add prices[index]
           to the current row at remaining_rod_length - (index + 1).
           Reading the current row allows repeated pieces of this length.
           For a length-2 piece and remainder 5, taking one leaves length 3,
           whose current-row answer can already include another length-2
           piece. The length-1 option ensures the full remainder is used.
        6. Store max(not_take, take) at the current remaining length. These
           are alternative cuttings, so compare their prices rather than
           adding the two alternatives. For prices [2, 5, 7, 8, 10] and
           length 5, pieces of lengths 2 and 3 earn 5 + 7 = 12.
        7. Return the last row at rod_length. This includes every available
           piece length and gives the best price for the entire rod.

    Time Complexity:
        O(rod_length ** 2). The table has rod_length rows and rod_length + 1
        columns, and each cell requires constant work to initialize and fill.

    Space Complexity:
        O(rod_length ** 2) for max_price_dp, excluding the input.
        The remaining variables use constant additional space.
    """
    # Step 1: Allocate maximum prices for each piece prefix and remaining length.
    size: int = len(prices)
    max_price_dp: list[list[int]] = [[0] * (rod_length + 1) for _ in range(size)]

    # Step 2: Length-1 pieces always fill the remainder; no divisibility check needed.
    for remaining_rod_length in range(rod_length + 1):
        max_price_dp[0][remaining_rod_length] = remaining_rod_length * prices[0]

    # Step 3: Build later rows with remaining lengths increasing.
    for index in range(1, size):
        for remaining_rod_length in range(rod_length + 1):
            # Step 4: Exclude the current piece length using the previous row.
            not_take: int = max_price_dp[index - 1][remaining_rod_length]
            # Step 5: Include one piece; the current row permits repeated use.
            take: int = 0

            if (index + 1) <= remaining_rod_length:
                take = (
                    prices[index]
                    + max_price_dp[index][remaining_rod_length - (index + 1)]
                )

            # Step 6: Save the better price for this remaining length.
            max_price_dp[index][remaining_rod_length] = max(not_take, take)

    # Step 7: Read the best price for the entire rod using all piece lengths.
    return max_price_dp[size - 1][rod_length]


def rod_cutting_tabulation_space_optimization(
    prices: list[int], rod_length: int
) -> int:
    """Return the maximum selling price of the entire rod using two rows.

    Parameters:
        prices: Positive integer prices, where prices[i] buys length i + 1.
        rod_length: Positive integer rod length, equal to len(prices).

    Returns:
        The best total price using the entire rod. Lengths may be reused,
        and the rod may be sold uncut. Cuts cost nothing and remove no
        material. The input list is not modified.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation) with Space Optimization.

        1. Allocate prev_max_price_dp for lengths 0 through rod_length.
           Each entry stores the best price for filling that length exactly.
           Only the previous and current rows are needed, rather than a
           table containing every row.
        2. Initialize the previous row using only length-1 pieces. Every
           integer remainder can be filled by that many length-1 pieces,
           so multiply it by prices[0]. No divisibility check is needed:
           every integer is divisible by 1. Length 3 at price 2 earns 6;
           length zero earns zero.
        3. For each later piece length, allocate a fresh current row.
           Process remaining lengths in increasing order so smaller
           entries in this row are ready before larger entries need them.
           The current piece length is index + 1 because indexes start at 0.
        4. Read not_take from the previous row at the same remaining length.
           This excludes the current length and uses only shorter pieces.
        5. If the piece fits, calculate take by adding prices[index] to the
           current row at the remainder after taking it. The current row
           allows repeated pieces of this length. Taking length 2 from
           remainder 5 leaves 3, which can include another length-2 piece.
           If it does not fit, take stays 0. Length-1 pieces always allow
           the remainder to be filled exactly.
        6. Store max(not_take, take): compare these alternative cuttings
           rather than adding them. For prices [2, 5, 7, 8, 10] and length
           5, lengths 2 and 3 earn 5 + 7 = 12, the maximum price.
        7. Assign the finished row to prev_max_price_dp. Python assignment
           shares the list rather than copying it. A fresh current row in
           the next iteration keeps the two rows separate while updating.
        8. Return prev_max_price_dp[rod_length] after all lengths are processed.
           For a single price, this returns the initialized first row.

    Time Complexity:
        O(rod_length ** 2). Each available piece length requires a row,
        with constant work for each remaining length in that row.

    Space Complexity:
        O(rod_length) for the previous and current rows, excluding the input.
        At most two rows are needed at once.
    """
    # Step 1: Allocate a row of maximum prices.
    size: int = len(prices)
    prev_max_price_dp: list[int] = [0] * (rod_length + 1)

    # Step 2: Length-1 pieces fill every remainder; no divisibility check needed.
    for remaining_rod_length in range(rod_length + 1):
        prev_max_price_dp[remaining_rod_length] = remaining_rod_length * prices[0]

    # Step 3: Build a fresh row with remaining lengths increasing.
    for index in range(1, size):
        current_max_price_dp: list[int] = [0] * (rod_length + 1)
        for remaining_rod_length in range(rod_length + 1):
            # Step 4: Exclude this piece length using the previous row.
            not_take: int = prev_max_price_dp[remaining_rod_length]
            # Step 5: Include one piece; the current row permits reuse.
            take: int = 0
            if (index + 1) <= remaining_rod_length:
                take = (
                    prices[index]
                    + current_max_price_dp[remaining_rod_length - (index + 1)]
                )
            # Step 6: Save the better selling price.
            current_max_price_dp[remaining_rod_length] = max(not_take, take)
        # Step 7: Keep the completed row for the next piece length.
        prev_max_price_dp = current_max_price_dp

    # Step 8: Read the best price for the entire rod.
    return prev_max_price_dp[rod_length]


def rod_cutting_tabulation_space_optimization_2(
    prices: list[int], rod_length: int
) -> int:
    """Return the maximum selling price of the entire rod using one array.

    Parameters:
        prices: Positive integer prices for lengths 1 through rod_length.
            prices[i] is the price of a piece of length i + 1.
        rod_length: Positive integer original length; must equal len(prices).

    Returns:
        The greatest total price from pieces whose lengths sum exactly to
        rod_length. Lengths may be reused, and selling the rod uncut is
        allowed. Cuts cost nothing and remove no material.
        The prices list is not modified.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation) with Space Optimization.

        1. Allocate prev_max_price_dp for lengths 0 through rod_length.
           Each position stores the best price for filling that length
           exactly. Reuse this one array for every available piece length.
        2. Initialize using only length-1 pieces: multiply each remaining
           length by prices[0]. Every integer is divisible by 1, so no
           divisibility check is needed. For length 3 and price 2, three
           pieces earn 6. Length zero earns zero.
        3. Process later piece lengths starting at index 1, because length
           1 is already included. Visit remaining lengths in increasing
           order. The piece length being considered is index + 1.
        4. Read not_take from the current position before overwriting it.
           That position still holds the best answer using shorter piece
           lengths, so it represents excluding the current piece length.
        5. Start take at 0. If the piece fits, add prices[index] to the
           entry at remaining_rod_length - (index + 1). That smaller entry
           has already been updated in this pass, allowing repeated pieces
           of the current length. Iterating backward would prevent this
           reuse within the pass. Length-1 pieces fill any leftover length.
        6. Replace the current position with max(not_take, take). Compare
           these alternative cuttings rather than adding their prices.
           For prices [1, 6, 7, 8, 9, 10], processing length 2 gives values
           6, 12, and 18 at remaining lengths 2, 4, and 6. Each update uses
           the smaller updated entry, permitting three length-2 pieces.
        7. Return the entry at rod_length after all piece lengths are
           processed. For prices [2, 5, 7, 8, 10] and length 5, lengths
           2 and 3 earn the maximum price 12. With a single price, return
           the initialized entry directly.

    Time Complexity:
        O(rod_length ** 2). Each available piece length requires constant
        work for each remaining length in the array.

    Space Complexity:
        O(rod_length) for prev_max_price_dp, excluding the input.
        Other variables use constant additional space.
    """
    # Step 1: Allocate one array of maximum prices.
    size: int = len(prices)
    prev_max_price_dp: list[int] = [0] * (rod_length + 1)

    # Step 2: Length-1 pieces fill every remainder; no divisibility check needed.
    for remaining_rod_length in range(rod_length + 1):
        prev_max_price_dp[remaining_rod_length] = remaining_rod_length * prices[0]

    # Step 3: Process later piece lengths with remaining lengths increasing.
    for index in range(1, size):
        for remaining_rod_length in range(rod_length + 1):
            # Step 4: Read the shorter-piece answer before overwriting it.
            not_take: int = prev_max_price_dp[remaining_rod_length]
            # Step 5: Include one piece using an already updated smaller entry.
            take: int = 0

            if (index + 1) <= remaining_rod_length:
                take = (
                    prices[index]
                    + prev_max_price_dp[remaining_rod_length - (index + 1)]
                )
            # Step 6: Replace this entry with the better selling price.
            prev_max_price_dp[remaining_rod_length] = max(not_take, take)

    # Step 7: Read the best selling price for the entire rod.
    return prev_max_price_dp[rod_length]


def solve() -> None:
    # Sample from the question.
    prices = [2, 5, 7, 8, 10]
    rod_size = 5
    expected = 12
    result = rod_cutting_recursion(prices, rod_size)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum rod length and price.
    prices = [1]
    rod_length = 1
    expected = 1
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One piece with a larger price.
    prices = [7]
    rod_length = 1
    expected = 7
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two units are best sold whole.
    prices = [2, 7]
    rod_length = 2
    expected = 7
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two length-one pieces beat an uncut rod.
    prices = [5, 3]
    rod_length = 2
    expected = 10
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cutting and selling whole tie.
    prices = [2, 4]
    rod_length = 2
    expected = 4
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Keeping the rod uncut is best.
    prices = [1, 3, 4, 12]
    rod_length = 4
    expected = 12
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-one pieces are best.
    prices = [3, 5, 7, 8]
    rod_length = 4
    expected = 12
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-two pieces are best.
    prices = [1, 6, 7, 8, 9, 10]
    rod_length = 6
    expected = 18
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Mixed lengths two and three.
    prices = [1, 5, 8, 9, 10]
    rod_length = 5
    expected = 13
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-three pieces are best.
    prices = [1, 2, 10, 4, 5, 6]
    rod_length = 6
    expected = 20
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Odd length needs a shorter piece too.
    prices = [2, 7, 8, 9, 10]
    rod_length = 5
    expected = 16
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All prices identical.
    prices = [5, 5, 5, 5, 5]
    rod_length = 5
    expected = 25
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing prices.
    prices = [9, 7, 5, 3, 1]
    rod_length = 5
    expected = 45
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Linear prices give many optimal cuttings.
    prices = [2, 4, 6, 8, 10]
    rod_length = 5
    expected = 10
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unsorted prices with mixed optimal cuts.
    prices = [1, 10, 2, 3, 4]
    rod_length = 5
    expected = 21
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A longer piece outweighs several shorter ones.
    prices = [1, 2, 3, 20, 5]
    rod_length = 5
    expected = 21
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Length-two pieces plus a length-one remainder.
    prices = [1, 9, 2, 3, 4, 5, 6]
    rod_length = 7
    expected = 28
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Classic eight-unit example.
    prices = [1, 5, 8, 9, 10, 17, 17, 20]
    rod_length = 8
    expected = 22
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large prices with a short rod.
    prices = [1000000, 1, 1]
    rod_length = 3
    expected = 3000000
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large whole-rod price.
    prices = [1, 2, 3, 4, 1000000]
    rod_length = 5
    expected = 1000000
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several combinations tie for the optimum.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every price is the smallest allowed value.
    prices = [1, 1, 1, 1, 1, 1]
    rod_length = 6
    expected = 6
    result = rod_cutting_recursion(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Memoization: maximize the selling price of the entire rod.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum rod length and price.
    prices = [1]
    rod_length = 1
    expected = 1
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One piece with a larger price.
    prices = [7]
    rod_length = 1
    expected = 7
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two units are best sold whole.
    prices = [2, 7]
    rod_length = 2
    expected = 7
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two length-one pieces beat an uncut rod.
    prices = [5, 3]
    rod_length = 2
    expected = 10
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cutting and selling whole tie.
    prices = [2, 4]
    rod_length = 2
    expected = 4
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Keeping the rod uncut is best.
    prices = [1, 3, 4, 12]
    rod_length = 4
    expected = 12
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-one pieces are best.
    prices = [3, 5, 7, 8]
    rod_length = 4
    expected = 12
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-two pieces are best.
    prices = [1, 6, 7, 8, 9, 10]
    rod_length = 6
    expected = 18
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Mixed lengths two and three.
    prices = [1, 5, 8, 9, 10]
    rod_length = 5
    expected = 13
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-three pieces are best.
    prices = [1, 2, 10, 4, 5, 6]
    rod_length = 6
    expected = 20
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Odd length needs a shorter piece too.
    prices = [2, 7, 8, 9, 10]
    rod_length = 5
    expected = 16
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All prices identical.
    prices = [5, 5, 5, 5, 5]
    rod_length = 5
    expected = 25
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing prices.
    prices = [9, 7, 5, 3, 1]
    rod_length = 5
    expected = 45
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Linear prices give many optimal cuttings.
    prices = [2, 4, 6, 8, 10]
    rod_length = 5
    expected = 10
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unsorted prices with mixed optimal cuts.
    prices = [1, 10, 2, 3, 4]
    rod_length = 5
    expected = 21
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A longer piece outweighs several shorter ones.
    prices = [1, 2, 3, 20, 5]
    rod_length = 5
    expected = 21
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Length-two pieces plus a length-one remainder.
    prices = [1, 9, 2, 3, 4, 5, 6]
    rod_length = 7
    expected = 28
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Classic eight-unit example.
    prices = [1, 5, 8, 9, 10, 17, 17, 20]
    rod_length = 8
    expected = 22
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large prices with a short rod.
    prices = [1000000, 1, 1]
    rod_length = 3
    expected = 3000000
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large whole-rod price.
    prices = [1, 2, 3, 4, 1000000]
    rod_length = 5
    expected = 1000000
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several combinations tie for optimum.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every price is the smallest allowed value.
    prices = [1, 1, 1, 1, 1, 1]
    rod_length = 6
    expected = 6
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod with many repeated states.
    prices = [
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        42,
        43,
        44,
        45,
        46,
        47,
        48,
        49,
        50,
        51,
        52,
        53,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
    ]
    rod_length = 60
    expected = 60
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod benefits from repeated length-two pieces.
    prices = [
        1,
        10,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
    ]
    rod_length = 60
    expected = 300
    result = rod_cutting_memoization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximize the selling price of the entire rod.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum rod length and price.
    prices = [1]
    rod_length = 1
    expected = 1
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One piece with a larger price.
    prices = [7]
    rod_length = 1
    expected = 7
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two units are best sold whole.
    prices = [2, 7]
    rod_length = 2
    expected = 7
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two length-one pieces beat an uncut rod.
    prices = [5, 3]
    rod_length = 2
    expected = 10
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cutting and selling whole tie.
    prices = [2, 4]
    rod_length = 2
    expected = 4
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Keeping the rod uncut is best.
    prices = [1, 3, 4, 12]
    rod_length = 4
    expected = 12
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-one pieces are best.
    prices = [3, 5, 7, 8]
    rod_length = 4
    expected = 12
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-two pieces are best.
    prices = [1, 6, 7, 8, 9, 10]
    rod_length = 6
    expected = 18
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Mixed lengths two and three.
    prices = [1, 5, 8, 9, 10]
    rod_length = 5
    expected = 13
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-three pieces are best.
    prices = [1, 2, 10, 4, 5, 6]
    rod_length = 6
    expected = 20
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Odd length needs a shorter piece too.
    prices = [2, 7, 8, 9, 10]
    rod_length = 5
    expected = 16
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All prices identical.
    prices = [5, 5, 5, 5, 5]
    rod_length = 5
    expected = 25
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing prices.
    prices = [9, 7, 5, 3, 1]
    rod_length = 5
    expected = 45
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Linear prices give many optimal cuttings.
    prices = [2, 4, 6, 8, 10]
    rod_length = 5
    expected = 10
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unsorted prices with mixed optimal cuts.
    prices = [1, 10, 2, 3, 4]
    rod_length = 5
    expected = 21
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A longer piece outweighs several shorter ones.
    prices = [1, 2, 3, 20, 5]
    rod_length = 5
    expected = 21
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Length-two pieces plus a length-one remainder.
    prices = [1, 9, 2, 3, 4, 5, 6]
    rod_length = 7
    expected = 28
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Classic eight-unit example.
    prices = [1, 5, 8, 9, 10, 17, 17, 20]
    rod_length = 8
    expected = 22
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large prices with a short rod.
    prices = [1000000, 1, 1]
    rod_length = 3
    expected = 3000000
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large whole-rod price.
    prices = [1, 2, 3, 4, 1000000]
    rod_length = 5
    expected = 1000000
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several combinations tie for optimum.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every price is the smallest allowed value.
    prices = [1, 1, 1, 1, 1, 1]
    rod_length = 6
    expected = 6
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod with linear prices.
    prices = [
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        42,
        43,
        44,
        45,
        46,
        47,
        48,
        49,
        50,
        51,
        52,
        53,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
    ]
    rod_length = 60
    expected = 60
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod benefits from repeated length-two pieces.
    prices = [
        1,
        10,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
    ]
    rod_length = 60
    expected = 300
    result = rod_cutting_tabulation(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized tabulation: maximize the price of the entire rod.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum rod length and price.
    prices = [1]
    rod_length = 1
    expected = 1
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One piece with a larger price.
    prices = [7]
    rod_length = 1
    expected = 7
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two units are best sold whole.
    prices = [2, 7]
    rod_length = 2
    expected = 7
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two length-one pieces beat an uncut rod.
    prices = [5, 3]
    rod_length = 2
    expected = 10
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cutting and selling whole tie.
    prices = [2, 4]
    rod_length = 2
    expected = 4
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Keeping the rod uncut is best.
    prices = [1, 3, 4, 12]
    rod_length = 4
    expected = 12
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-one pieces are best.
    prices = [3, 5, 7, 8]
    rod_length = 4
    expected = 12
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-two pieces are best.
    prices = [1, 6, 7, 8, 9, 10]
    rod_length = 6
    expected = 18
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Mixed lengths two and three.
    prices = [1, 5, 8, 9, 10]
    rod_length = 5
    expected = 13
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-three pieces are best.
    prices = [1, 2, 10, 4, 5, 6]
    rod_length = 6
    expected = 20
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Odd length needs a shorter piece too.
    prices = [2, 7, 8, 9, 10]
    rod_length = 5
    expected = 16
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All prices identical.
    prices = [5, 5, 5, 5, 5]
    rod_length = 5
    expected = 25
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing prices.
    prices = [9, 7, 5, 3, 1]
    rod_length = 5
    expected = 45
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Linear prices give many optimal cuttings.
    prices = [2, 4, 6, 8, 10]
    rod_length = 5
    expected = 10
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unsorted prices with mixed optimal cuts.
    prices = [1, 10, 2, 3, 4]
    rod_length = 5
    expected = 21
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A longer piece outweighs several shorter ones.
    prices = [1, 2, 3, 20, 5]
    rod_length = 5
    expected = 21
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Length-two pieces plus a length-one remainder.
    prices = [1, 9, 2, 3, 4, 5, 6]
    rod_length = 7
    expected = 28
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Classic eight-unit example.
    prices = [1, 5, 8, 9, 10, 17, 17, 20]
    rod_length = 8
    expected = 22
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large prices with a short rod.
    prices = [1000000, 1, 1]
    rod_length = 3
    expected = 3000000
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large whole-rod price.
    prices = [1, 2, 3, 4, 1000000]
    rod_length = 5
    expected = 1000000
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several combinations tie for optimum.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every price is the smallest allowed value.
    prices = [1, 1, 1, 1, 1, 1]
    rod_length = 6
    expected = 6
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod with linear prices.
    prices = [
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
        42,
        43,
        44,
        45,
        46,
        47,
        48,
        49,
        50,
        51,
        52,
        53,
        54,
        55,
        56,
        57,
        58,
        59,
        60,
    ]
    rod_length = 60
    expected = 60
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod benefits from repeated length-two pieces.
    prices = [
        1,
        10,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
    ]
    rod_length = 60
    expected = 300
    result = rod_cutting_tabulation_space_optimization(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single-array tabulation: maximize the price of the entire rod.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum rod length and price.
    prices = [1]
    rod_length = 1
    expected = 1
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One piece with a larger price.
    prices = [7]
    rod_length = 1
    expected = 7
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two units are best sold whole.
    prices = [2, 7]
    rod_length = 2
    expected = 7
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two length-one pieces beat an uncut rod.
    prices = [5, 3]
    rod_length = 2
    expected = 10
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Cutting and selling whole tie.
    prices = [2, 4]
    rod_length = 2
    expected = 4
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Keeping the rod uncut is best.
    prices = [1, 3, 4, 12]
    rod_length = 4
    expected = 12
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-one pieces are best.
    prices = [3, 5, 7, 8]
    rod_length = 4
    expected = 12
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-two pieces are best.
    prices = [1, 6, 7, 8, 9, 10]
    rod_length = 6
    expected = 18
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Mixed lengths two and three.
    prices = [1, 5, 8, 9, 10]
    rod_length = 5
    expected = 13
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated length-three pieces are best.
    prices = [1, 2, 10, 4, 5, 6]
    rod_length = 6
    expected = 20
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Odd length needs a shorter piece too.
    prices = [2, 7, 8, 9, 10]
    rod_length = 5
    expected = 16
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All prices identical.
    prices = [5, 5, 5, 5, 5]
    rod_length = 5
    expected = 25
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing prices.
    prices = [9, 7, 5, 3, 1]
    rod_length = 5
    expected = 45
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Linear prices give many optimal cuttings.
    prices = [2, 4, 6, 8, 10]
    rod_length = 5
    expected = 10
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unsorted prices with mixed optimal cuts.
    prices = [1, 10, 2, 3, 4]
    rod_length = 5
    expected = 21
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A longer piece outweighs several shorter ones.
    prices = [1, 2, 3, 20, 5]
    rod_length = 5
    expected = 21
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Length-two pieces plus a length-one remainder.
    prices = [1, 9, 2, 3, 4, 5, 6]
    rod_length = 7
    expected = 28
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Classic eight-unit example.
    prices = [1, 5, 8, 9, 10, 17, 17, 20]
    rod_length = 8
    expected = 22
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large prices with a short rod.
    prices = [1000000, 1, 1]
    rod_length = 3
    expected = 3000000
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Large whole-rod price.
    prices = [1, 2, 3, 4, 1000000]
    rod_length = 5
    expected = 1000000
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several combinations tie for optimum.
    prices = [2, 5, 7, 8, 10]
    rod_length = 5
    expected = 12
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every price is the smallest allowed value.
    prices = [1, 1, 1, 1, 1, 1]
    rod_length = 6
    expected = 6
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod with linear prices.
    prices = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60]
    rod_length = 60
    expected = 60
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Larger rod benefits from repeated length-two pieces.
    prices = [1, 10, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    rod_length = 60
    expected = 300
    result = rod_cutting_tabulation_space_optimization_2(prices, rod_length)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
