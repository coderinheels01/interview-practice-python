"""DP 48. Matrix Chain Multiplication

Problem Statement:
    Given a list of dimensions nums, find the minimum number of scalar
    multiplications needed to multiply the corresponding chain of matrices.
    For 1 <= i < len(nums), matrix A_i has nums[i - 1] rows and nums[i]
    columns. Keep the matrices in their original order and choose how
    to group them with parentheses.

    Multiplying a p-by-q matrix by a q-by-r matrix costs p * q * r scalar
    multiplications and produces a p-by-r matrix. Return the minimum cost.

Constraints (takeUforward practice version):
    2 <= len(nums) <= 100
    1 <= nums[i] <= 100

Original Examples:
    1. Input: nums = [10, 15, 20, 25]
       Output: 8_000
       Multiplying (A1 * A2) first costs 3,000, and multiplying the
       result by A3 costs 5,000. Grouping A2 and A3 first costs 11,250.

    2. Input: nums = [4, 2, 3]
       Output: 24
       There are two matrices, and multiplying them costs 4 * 2 * 3.

Added Practice Examples:
    1. Input: nums = [2, 7]
       Output: 0
       A single matrix requires zero scalar multiplications.

    2. Input: nums = [50, 5, 100, 10]
       Output: 7_500
       Multiply A2 and A3 first for 5,000, then multiply A1 by
       the result for another 2,500.

    3. Input: nums = [3, 3, 3, 3, 3]
       Output: 81
       Every grouping uses three products of 3-by-3 matrices.
       Each product costs 27 scalar multiplications.

Sources:
    https://www.youtube.com/watch?v=vRVfmbCFW7Y
    https://www.youtube.com/watch?v=pDCXsbAw5Cg&list=PLgUwDviBIf0qUlt5H_kiKYaNSqJ81PMMY&index=50
    https://takeuforward.org/practice/dsa/matrix-chain-multiplication
"""


def matrix_chain_multiplication_recursion(nums: list[int]) -> int:
    """Return the minimum scalar multiplication cost for a matrix chain.

    Args:
        nums: A list of at least two positive dimensions. Matrix i
            has nums[i - 1] rows and nums[i] columns, starting at i = 1.

    Returns:
        The minimum number of scalar multiplications needed to combine
        the matrices in their original order.

    The function reads nums without modifying it.

    Approach:
        Exhaustive recursion over matrix-chain splits.

        1. Start with matrices 1 through len(nums) - 1. Each recursive
           call has its own start and end and returns the cheapest cost
           for that range. A single matrix needs zero multiplications.
        2. Try splitting after each matrix from start through end - 1.
           The left call covers start through middle. The right call
           covers middle + 1 through end. Each call counts the work to
           reduce its own group to one matrix.
        3. Add the two group costs and the cost of multiplying their
           results, nums[start - 1] * nums[middle] * nums[end].
           For [10, 15, 20, 25], splitting after matrix 2 costs 3,000
           to build the left matrix and zero for the single right
           matrix. Multiplying the 10-by-20 left result by the 20-by-25
           right matrix costs 5,000 more, for a total of 8,000.
        4. Keep the smallest total in a variable local to this call.
           It starts at infinity, and the first split supplies an
           integer cost. Return the cheapest split as an integer.

    Time Complexity:
        O(3^m), where m is the number of matrices. Every split makes
        two recursive calls, and overlapping ranges are recomputed.
        This is impractical at the maximum input size.

    Space Complexity:
        O(m) auxiliary space, excluding the input. The recursion stack
        can grow by one frame each time a range shrinks by one matrix.
    """
    size: int = len(nums)

    def min_operations(start: int, end: int) -> int:
        # 1. A chain of one matrix costs zero.
        min_steps: int | float = float("inf")
        if start == end:
            return 0

        # 2. Try each split into two nonempty groups.
        for middle in range(start, end):
            # 3. Count both group costs and the final multiplication.
            current_steps: int = (
                nums[start - 1] * nums[middle] * nums[end]
                + min_operations(start=start, end=middle)
                + min_operations(start=middle + 1, end=end)
            )
            # 4. Keep the cheapest split for this call.
            min_steps = min(min_steps, current_steps)

        return int(min_steps)

    # 1. Start with the full chain.
    return min_operations(start=1, end=size - 1)


def matrix_chain_multiplication_memoization(nums: list[int]) -> int:
    """Return the minimum scalar multiplication cost for a matrix chain.

    Args:
        nums: At least two positive dimensions. Matrix i has nums[i - 1]
            rows and nums[i] columns, starting at i = 1.

    Returns:
        The minimum cost of multiplying the matrices in their original order.

    The function reads nums without modifying it.

    Approach:
        Top-down dynamic programming (memoization).

        1. Create a cache indexed by the first and last matrix in a
           group. None marks a cost that has yet to be computed.
        2. A single matrix costs zero. For a larger group, return its
           cached cost if an earlier call already computed it.
        3. Try every split. Add the costs of preparing the left and
           right groups, then add the cost of multiplying their results.
           For [10, 15, 20, 25], splitting after matrix 2 costs 3,000
           for the left group, zero for the right group, and 5,000
           for the final multiplication.
        4. After checking every split, store and return the minimum.
           Later calls for the same group can reuse that cost.
        5. Start with the full chain, from matrix 1 to len(nums) - 1.

    Time Complexity:
        O(m^3), where m is the number of matrices. There are O(m^2)
        groups, and each group checks up to O(m) splits once.

    Space Complexity:
        O(m^2) auxiliary space, excluding the input. The cache uses
        quadratic space and the recursion stack uses O(m) space.
    """
    # 1. Allocate a cache for the costs of matrix groups.
    size: int = len(nums)
    mcm_steps_dp: list[list[int | None]] = [[None] * size for _ in range(size)]

    def min_operations(start: int, end: int) -> int:
        # 2. Handle the base case or reuse a computed cost.
        if start == end:
            return 0

        if mcm_steps_dp[start][end] is not None:
            return mcm_steps_dp[start][end]
        min_steps: float = float("inf")
        # 3. Try every split and count the three costs.
        for middle in range(start, end):
            current_steps: int = (
                nums[start - 1] * nums[middle] * nums[end]
                + min_operations(start=start, end=middle)
                + min_operations(start=middle + 1, end=end)
            )
            min_steps = min(current_steps, min_steps)
        # 4. Cache the minimum after checking all splits.
        mcm_steps_dp[start][end] = int(min_steps)

        return mcm_steps_dp[start][end]

    # 5. Start with the entire chain.
    return min_operations(start=1, end=size - 1)


def matrix_chain_multiplication_tabulation(nums: list[int]) -> int:
    """Return the minimum scalar multiplication cost for a matrix chain.

    Args:
        nums: At least two positive dimensions. Matrix i has nums[i - 1]
            rows and nums[i] columns, starting at i = 1.

    Returns:
        The minimum cost of multiplying the matrices in their original order.

    The function reads nums without modifying it.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Allocate a table of zeros. Entry dp[start][end] represents
           the cheapest cost for matrices start through end. The diagonal
           already holds zero because a single matrix needs no multiplication.
        2. Visit start indices backward so the later row needed for the
           right group is ready. Start at size - 1, the last matrix.
           Its inner loop runs zero times. Python excludes the stop value,
           so stopping at 0 makes 1 the last row visited. Stopping at -1
           would visit row 0, which has no matrix in this numbering.
        3. For each start, move end forward from start + 1. This skips
           the diagonal and fills the earlier columns needed for the
           left group. For size = 4, dp[2][3] is filled on the previous
           row and dp[1][2] on the current row before dp[1][3].
        4. Try splitting after each matrix from start through end - 1.
           Add the two saved group costs and the cost of multiplying
           their results. Store the smallest total for this interval.
        5. Return the cost for the full chain, from matrix 1 to size - 1.

    Time Complexity:
        O(m^3), where m is the number of matrices. There are O(m^2)
        intervals, and each tries up to O(m) splits.

    Space Complexity:
        O(m^2) auxiliary space, excluding the input. The table stores
        the minimum costs for matrix intervals.
    """
    # 1. Initialize the table, including the zero-cost diagonal.
    size: int = len(nums)
    mcm_steps_dp: list[list[int]] = [[0] * size for _ in range(size)]

    # 2. Fill later rows first and stop before unused row zero.
    for start_index in range(size - 1, 0, -1):
        # 3. Fill earlier columns first, starting just above the diagonal.
        for end_index in range(start_index + 1, size):
            # 4. Try all splits and store the cheapest total.
            min_steps: float | int = float("inf")
            for middle_index in range(start_index, end_index):
                current_steps: int = (
                    nums[start_index - 1] * nums[middle_index] * nums[end_index]
                    + mcm_steps_dp[start_index][middle_index]
                    + mcm_steps_dp[middle_index + 1][end_index]
                )
                min_steps = min(min_steps, current_steps)
            mcm_steps_dp[start_index][end_index] = int(min_steps)

    # 5. Read the cost for the full chain.
    return mcm_steps_dp[1][size - 1]


def solve() -> None:
    nums = [10, 15, 20, 25]
    expected = 8_000
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single matrix needs no multiplications.
    nums = [2, 7]
    expected = 0
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two matrices have only one grouping.
    nums = [4, 2, 3]
    expected = 24
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiply the left pair first when it is cheaper.
    nums = [10, 100, 5, 50]
    expected = 7_500
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiply the right pair first when it is cheaper.
    nums = [50, 5, 100, 10]
    expected = 7_500
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest final split separates two pairs.
    nums = [2, 20, 3, 20, 2]
    expected = 252
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every grouping ties for equal square matrices.
    nums = [3, 3, 3, 3, 3]
    expected = 81
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the minimum dimension in every matrix.
    nums = [1, 1, 1, 1]
    expected = 2
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum dimension throughout a longer recursive chain.
    nums = [100] * 13
    expected = 11_000_000
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both dimension bounds in one chain.
    nums = [100, 1, 100, 1]
    expected = 200
    result = matrix_chain_multiplication_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find the cheapest grouping from the original example.
    nums = [10, 15, 20, 25]
    expected = 8_000
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single matrix needs no multiplications.
    nums = [2, 7]
    expected = 0
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two matrices have only one grouping.
    nums = [4, 2, 3]
    expected = 24
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiply the left pair first when it is cheaper.
    nums = [10, 100, 5, 50]
    expected = 7_500
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiply the right pair first when it is cheaper.
    nums = [50, 5, 100, 10]
    expected = 7_500
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest final split separates two pairs.
    nums = [2, 20, 3, 20, 2]
    expected = 252
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every grouping ties for equal square matrices.
    nums = [3, 3, 3, 3, 3]
    expected = 81
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both dimension bounds in one chain.
    nums = [100, 1, 100, 1]
    expected = 200
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum number of dimensions at the minimum value.
    nums = [1] * 100
    expected = 98
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum number of dimensions at the maximum value.
    nums = [100] * 100
    expected = 98_000_000
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Compare different groupings of a six-matrix chain.
    nums = [30, 35, 15, 5, 10, 20, 25]
    expected = 15_125
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose cheaper groupings within both sides of a split.
    nums = [5, 10, 3, 12, 5, 50, 6]
    expected = 2_010
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Group a chain with steadily increasing dimensions.
    nums = [1, 2, 3, 4, 5]
    expected = 38
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose a split with a different shared dimension.
    nums = [40, 20, 30, 10, 30]
    expected = 26_000
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternate the minimum and maximum dimensions at the input limit.
    nums = [1, 100] * 50
    expected = 5_048
    result = matrix_chain_multiplication_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Compare both splits in the original three-matrix chain.
    nums = [10, 15, 20, 25]
    expected = 8_000
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single matrix needs no multiplications.
    nums = [2, 7]
    expected = 0
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two matrices have only one grouping.
    nums = [4, 2, 3]
    expected = 24
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiply the left pair first when it is cheaper.
    nums = [10, 100, 5, 50]
    expected = 7_500
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiply the right pair first when it is cheaper.
    nums = [50, 5, 100, 10]
    expected = 7_500
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The cheapest final split separates two pairs.
    nums = [2, 20, 3, 20, 2]
    expected = 252
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every grouping ties for equal square matrices.
    nums = [3, 3, 3, 3, 3]
    expected = 81
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both dimension bounds in one chain.
    nums = [100, 1, 100, 1]
    expected = 200
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum number of dimensions at the minimum value.
    nums = [1] * 100
    expected = 98
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum number of dimensions at the maximum value.
    nums = [100] * 100
    expected = 98_000_000
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Compare different groupings of a six-matrix chain.
    nums = [30, 35, 15, 5, 10, 20, 25]
    expected = 15_125
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose cheaper groupings within both sides of a split.
    nums = [5, 10, 3, 12, 5, 50, 6]
    expected = 2_010
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Group a chain with steadily increasing dimensions.
    nums = [1, 2, 3, 4, 5]
    expected = 38
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose a split with a different shared dimension.
    nums = [40, 20, 30, 10, 30]
    expected = 26_000
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternate the minimum and maximum dimensions at the input limit.
    nums = [1, 100] * 50
    expected = 5_048
    result = matrix_chain_multiplication_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
