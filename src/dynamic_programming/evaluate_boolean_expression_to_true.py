"""DP 52. Evaluate Boolean Expression to True

Problem Statement:
    Given a Boolean expression expr, count how many different ways you can
    fully group it with parentheses so that the result is true. Return the
    count modulo 1_000_000_007.

    Keep all operands and operators in their original order. Each operation
    must combine exactly two operands or grouped results. Parentheses decide
    the order of evaluation. Extra parentheses around the same group do not
    create a new way. A single operand already counts as one grouping.

    T means true and F means false. The operators work as follows:
        & (AND) is true when both sides are true.
        | (OR) is true when at least one side is true.
        ^ (XOR) is true when exactly one side is true.

Constraints:
    1 <= len(expr) <= 100
    The string alternates between operands and operators, starting and
    ending with an operand. It contains only T, F, &, |, and ^.

Original Examples:
    1. Input: expr = "T|T&F^T"
       Output: 4
       Of the five possible groupings, only ((T|(T&F))^T) is false.

    2. Input: expr = "T^F|F"
       Output: 2
       Both ((T^F)|F) and (T^(F|F)) are true.

Added Practice Examples:
    1. Input: expr = "T"
       Output: 1
       The single operand is already true.

    2. Input: expr = "T^T"
       Output: 0
       Both operands are true, so XOR returns false.

    3. Input: expr = "T|F&F"
       Output: 1
       (T|(F&F)) is true, while ((T|F)&F) is false.

Sources:
    https://www.youtube.com/watch?v=MM7fXopgyjw
    https://takeuforward.org/practice/dsa/different-ways-to-evaluate-a-boolean-expression
"""


def count_true_parenthesizations_recursion(expr: str) -> int:
    """Count the ways to fully parenthesize expr so it evaluates to True.

    Args:
        expr: A valid expression of 1 to 100 characters alternating between
            operands (T or F) and operators (&, |, or ^). It starts and ends
            with an operand. The function leaves the string unchanged.

    Returns:
        The number of distinct groupings that produce True, modulo
        1_000_000_007. A single T gives 1 and a single F gives 0.

    Approach:
        Divide and Conquer

        1. Record the expression length and the modulus. Each recursive call
           counts groupings for an inclusive range of character indices.
           The flag need_true tells the call which result to count.
        2. An empty range has no groupings. A single operand has one grouping,
           so return 1 if it matches the requested result and 0 otherwise.
           For example, F counts as one way when need_true is False.
        3. Try each operator as the last operation in the range. Start one
           position after the first operand and step by two to visit only
           operators. Each full grouping has exactly one last operation.
        4. Count both True and False groupings on each side of the operator.
           A False result can help the whole expression become True. For
           example, in (T&F)^T, the left side is False and the right is True.
        5. Multiply one left count by one right count because every grouping
           on the left can pair with every grouping on the right. Three left
           choices and two right choices give 2 + 2 + 2 = 6 pairs. Add only
           the pairs that give the requested result. AND needs both sides
           true, OR needs at least one, and XOR needs exactly one for True.
        6. Return the total across all splits modulo 1_000_000_007. Even if
           each contribution is small, their sum can exceed the modulus.
        7. Ask for True over the entire expression to get the final count.

    Time Complexity:
        O(5^n), where n is the number of operands. Across all splits, each
        smaller operand count occurs in four recursive calls, so adding one
        operand multiplies the call count by five. This is impractical for
        the largest valid inputs.

    Space Complexity:
        O(n) extra space, excluding the input. Up to n recursive calls can
        be active at once, each holding indices, a flag, and a few counts.
    """
    # 1. Set the expression length and modulus.
    size: int = len(expr)
    MOD: int = 1_000_000_007

    def count_ways(start_index: int, end_index: int, need_true: bool) -> int:
        # 2. Count an empty range or a single operand directly.
        if start_index > end_index:
            return 0

        if start_index == end_index:
            if need_true:
                return 1 if expr[start_index] == "T" else 0
            return 1 if expr[start_index] == "F" else 0

        ways: int = 0

        # 3. Try each operator as the final operation.
        for operator_index in range(start_index + 1, end_index, 2):
            # 4. Count both possible results on each side.
            left_true: int = count_ways(
                start_index=start_index, end_index=operator_index - 1, need_true=True
            )
            left_false: int = count_ways(
                start_index=start_index, end_index=operator_index - 1, need_true=False
            )
            right_true: int = count_ways(
                start_index=operator_index + 1, end_index=end_index, need_true=True
            )
            right_false: int = count_ways(
                start_index=operator_index + 1, end_index=end_index, need_true=False
            )

            # 5. Add the left and right pairings that match need_true.
            if expr[operator_index] == "&":
                if need_true:
                    ways += (left_true * right_true) % MOD
                else:
                    ways += (
                        (left_false * right_false) % MOD
                        + (left_false * right_true) % MOD
                        + (right_false * left_true) % MOD
                    ) % MOD
            elif expr[operator_index] == "|":
                if need_true:
                    ways += (
                        (left_true * right_true) % MOD
                        + (left_true * right_false) % MOD
                        + (right_true * left_false) % MOD
                    ) % MOD
                else:
                    ways += (left_false * right_false) % MOD
            elif expr[operator_index] == "^":
                if need_true:
                    ways += (left_true * right_false) % MOD + (
                        right_true * left_false
                    ) % MOD
                else:
                    ways += (
                        (left_false * right_false) % MOD
                        + (left_true * right_true) % MOD
                    ) % MOD
        # 6. Reduce the total after combining all splits.
        return ways % MOD

    # 7. Count True groupings for the full expression.
    return count_ways(start_index=0, end_index=size - 1, need_true=True)


def count_true_parenthesizations_memoization(expr: str) -> int:
    """Count the ways to fully parenthesize expr so it evaluates to True.

    Args:
        expr: A valid expression of 1 to 100 characters. It starts and ends
            with an operand (T or F) and alternates operands with operators
            (&, |, or ^). The function leaves the string unchanged.

    Returns:
        The number of distinct groupings that produce True, modulo
        1_000_000_007. A single T returns 1. A single F returns False,
        which Python treats as zero in arithmetic.

    Approach:
        Top-Down Interval Dynamic Programming with Memoization

        1. Give each inclusive range of character indices its own pair of
           counts. Python uses False as index 0 and True as index 1, so
           need_true selects which count to read or write in ways_count_dp.
        2. An empty range has no groupings. A single operand has one grouping
           if it matches the requested result. For example, F contributes
           one way when need_true is False and zero when it is True.
        3. Reuse a saved count for the same range and requested result.
           None marks an uncomputed count, so a saved zero is reusable too.
        4. Try each operator as the last operation. Start one position after
           the first operand and step by two to skip the other operands.
           Each full grouping has exactly one last operation.
        5. Count both True and False groupings on each side. A False result
           can help the full expression become True. In (T&F)^T, the left
           side is False and the right side is True, so XOR gives True.
        6. Pair each left grouping with each right grouping. For example,
           two left choices and three right choices make six pairs. Add the
           products for pairs that give the requested result. For True,
           AND needs both sides true, OR needs at least one true, and XOR
           needs exactly one true. For False, use the remaining pairs.
        7. After each split, save the running total modulo 1_000_000_007.
           Each recursive call covers a smaller range, so the current range
           finishes before another call can reuse its count.
        8. Request True for the entire expression, including both endpoints.

    Time Complexity:
        O(n³), where n is the length of expr. Each of O(n²) ranges has two
        possible results, and computing each one scans up to O(n) operators.

    Space Complexity:
        O(n²) extra space, excluding the input. The table stores two counts
        per range, and the recursive call stack uses O(n) space.
    """
    # 1. Allocate separate False and True slots for each range.
    size: int = len(expr)
    MOD: int = 1_000_000_007
    ways_count_dp: list[list[int | None]] = [
        [[None, None] for _ in range(size)] for _ in range(size)
    ]

    def count_ways(start_index: int, end_index: int, need_true: bool) -> int:
        # 2. Handle empty ranges and single operands directly.
        if start_index > end_index:
            return 0
        if start_index == end_index:
            if need_true:
                return 1 if expr[start_index] == "T" else False
            return 1 if expr[start_index] == "F" else False

        # 3. Reuse a saved count, including zero.
        if ways_count_dp[start_index][end_index][need_true] is not None:
            return ways_count_dp[start_index][end_index][need_true]

        ways: int = 0

        # 4. Visit only operators as possible final operations.
        for operator_index in range(start_index + 1, end_index, 2):
            # 5. Count both outcomes on each side of the split.
            left_true: int = count_ways(
                start_index=start_index, end_index=operator_index - 1, need_true=True
            )
            left_false: int = count_ways(
                start_index=start_index, end_index=operator_index - 1, need_true=False
            )
            right_true: int = count_ways(
                start_index=operator_index + 1, end_index=end_index, need_true=True
            )
            right_false: int = count_ways(
                start_index=operator_index + 1, end_index=end_index, need_true=False
            )

            # 6. Combine pairs that produce the requested result.
            operator: str = expr[operator_index]

            if operator == "&":
                if need_true:
                    ways += (left_true * right_true) % MOD
                else:
                    ways += (
                        (left_true * right_false) % MOD
                        + (left_false * right_true) % MOD
                        + (left_false * right_false)
                    ) % MOD

            elif operator == "|":
                if need_true:
                    ways += (
                        (left_true * right_false) % MOD
                        + (left_false * right_true) % MOD
                        + (left_true * right_true) % MOD
                    ) % MOD
                else:
                    ways += (left_false * right_false) % MOD
            else:
                if need_true:
                    ways += (
                        (left_true * right_false) % MOD
                        + (left_false * right_true) % MOD
                    ) % MOD
                else:
                    ways += (
                        (left_false * right_false) % MOD
                        + (left_true * right_true) % MOD
                    ) % MOD

            # 7. Save the running count after this split.
            ways_count_dp[start_index][end_index][need_true] = ways % MOD

        return ways % MOD

    # 8. Count True groupings for the entire expression.
    return count_ways(start_index=0, end_index=size - 1, need_true=True)


def solve() -> None:
    expr = "T|T&F^T"
    expected = 4
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&T"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&F"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|T"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|F"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^T"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^F"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F&T"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F&F"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|T"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|F"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F^T"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F^F"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^F|F"
    expected = 2
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|F&F"
    expected = 1
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&F^T"
    expected = 2
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|F^T"
    expected = 2
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^T^T^T"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&T&T&T"
    expected = 5
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|F|F|F"
    expected = 0
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|F&F^T|F&F"
    expected = 22
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^F&T|F^T&T|F^T"
    expected = 267
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|T|T|T|T|T|T|T|T"
    expected = 1430
    result = count_true_parenthesizations_recursion(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|T&F^T"
    expected = 4
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&T"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&F"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|T"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|F"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^T"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^F"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F&T"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F&F"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|T"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|F"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F^T"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F^F"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^F|F"
    expected = 2
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|F&F"
    expected = 1
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&F^T"
    expected = 2
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|F^T"
    expected = 2
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^T^T^T"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&T&T&T"
    expected = 5
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|F|F|F"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|F&F^T|F&F"
    expected = 22
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T^F&T|F^T&T|F^T"
    expected = 267
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|T|T|T|T|T|T|T|T"
    expected = 1430
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|" * 19 + "T"
    expected = 767263183
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T|" * 20 + "T"
    expected = 564120378
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "T&" * 49 + "T"
    expected = 765348450
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F|" * 24 + "T" + "|F" * 25
    expected = 765348450
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    expr = "F^" * 49 + "F"
    expected = 0
    result = count_true_parenthesizations_memoization(expr)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
