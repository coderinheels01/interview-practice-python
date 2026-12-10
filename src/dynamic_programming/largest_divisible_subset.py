"""DP 44. Largest Divisible Subset

Problem Statement:
    Given a list of distinct positive integers, return a subset with
    as many elements as possible. For every pair of values in the
    subset, one value must divide the other evenly. If several subsets
    have the maximum size, return any one of them in any order.

Constraints (LeetCode 368):
    1 <= len(nums) <= 1_000
    1 <= nums[i] <= 2_000_000_000
    All values in nums are distinct.

Original Examples (takeUforward):
    1. Input: nums = [1, 16, 7, 8, 4]
       Output: [1, 4, 8, 16]
       Each smaller value in the subset divides every larger value.

    2. Input: nums = [5, 7, 11]
       Output: [5]
       No pair satisfies the rule, so any singleton is valid.

Added Practice Examples:
    1. Input: nums = [2, 3, 6, 12]
       Output: [2, 6, 12]
       [3, 6, 12] is also valid. Since 2 and 3 cannot be in the
       same subset, the maximum size is three.

    2. Input: nums = [2_000_000_000]
       Output: [2_000_000_000]
       A single value forms a valid subset.

    3. Input: nums = [27, 3, 9, 81]
       Output: [3, 9, 27, 81]
       All four values can be used because each divides every
       larger value.

Sources:
    https://www.youtube.com/watch?v=gDuZwBW9VvM
    https://takeuforward.org/blogs/data-structure-and-algorithm/dynamic-programming/largest-divisible-subset
    https://leetcode.com/problems/largest-divisible-subset/
"""


def largest_divisible_subset_recursion(nums: list[int]) -> int:
    """Return the size of the largest pairwise divisible subset.

    Args:
        nums: A nonempty list of distinct positive integers.

    Returns:
        The maximum number of values you can pick so that one value
        in every pair divides the other.

    Long inputs can exceed Python's default recursion limit.

    Approach:
        Sorting and exhaustive recursion.

        1. Sort the values so smaller divisors come before their larger
           multiples. sorted(nums) creates a new list. Assigning it
           back to nums changes the local name in this function, so
           the caller's list keeps its original order.
        2. Start at index 0 with prev_index set to -1, meaning nothing
           has been picked yet. Return zero when no values remain.
        3. Try taking the current value if it is the first pick or the
           last picked value divides it evenly. Checking the last pick
           is enough because divisibility is transitive. For example,
           if 2 divides 4 and 4 divides 8, then 2 also divides 8.
           Count the new pick and pass its index to the next call.
        4. Also try skipping the current value, keeping the last picked
           index. For [2, 3, 9, 27], skipping 2 leaves room for the
           longer chain [3, 9, 27]. Return the larger of the two lengths.

    Time Complexity:
        O(2^n) in the worst case, where n is the number of values.
        Each position can lead to two recursive calls. This dominates
        the O(n log n) sorting cost.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The sorted copy
        holds n values, and the recursion stack can grow to O(n).
    """
    size: int = len(nums)
    # 1. Sort a copy so the caller's list keeps its order.
    nums = sorted(nums)

    def find_largest_divisible_subset(index: int, prev_index: int) -> int:
        # 2. Stop when there are no values left to consider.
        if index == size:
            return 0

        # 3. Take the value if it extends the divisible chain.
        take: int = 0
        if prev_index == -1 or nums[index] % nums[prev_index] == 0:
            take = 1 + find_largest_divisible_subset(index=index + 1, prev_index=index)

        # 4. Try skipping and return the better length.
        not_take: int = find_largest_divisible_subset(
            index=index + 1, prev_index=prev_index
        )

        return max(take, not_take)

    # 2. Start with no previous pick.
    return find_largest_divisible_subset(index=0, prev_index=-1)


def largest_divisible_subset_memoization(nums: list[int]) -> int:
    """Return the size of the largest pairwise divisible subset.

    Args:
        nums: A nonempty list of distinct positive integers.

    Returns:
        The largest number of values you can pick so that one value
        in every pair divides the other.

    Long inputs can exceed Python's default recursion limit.

    Approach:
        Top-down dynamic programming (memoization).

        1. Sort the values so divisors come before their larger multiples.
           sorted(nums) creates a new list. Assignment changes the local
           name nums, so the caller's list keeps its original order.
           Initialize the cache with None to distinguish an uncomputed
           state from a computed length of zero.
        2. Start at index 0 with prev_index set to -1 for no previous
           pick. At the end of the list, return zero. Otherwise, look up
           the best additional length using row index and column
           prev_index + 1. The offset gives -1 column zero and maps
           previous index zero to column one.
        3. Take the current value if nothing has been picked yet or
           the last picked value divides it. Use prev_index directly
           when reading nums. Checking the last pick is enough because
           divisibility is transitive. For example, if 2 divides 4 and
           4 divides 8, then 2 also divides 8. Count the current value
           and pass its index as the new previous pick.
        4. Also try skipping the current value while keeping the
           previous pick. Cache and return the larger length in the same
           column used for the lookup.

    Time Complexity:
        O(n^2), where n is the number of values. Initializing the cache
        takes quadratic time, and each recursive state is computed at most
        once. Sorting takes O(n log n) time.

    Space Complexity:
        O(n^2) auxiliary space, excluding the input. The cache dominates
        the O(n) space used by the sorted copy and recursion stack.
    """
    # 1. Sort a copy and initialize an empty cache.
    size: int = len(nums)
    nums = sorted(nums)
    subset_length_dp: list[list[int | None]] = [
        [None] * (size + 1) for _ in range(size + 1)
    ]

    def find_largest_divisible_subset(index: int, prev_index: int) -> int:
        # 2. Stop at the end or look up the state by its shifted column.
        if index == size:
            return 0

        prev_column = prev_index + 1
        if subset_length_dp[index][prev_column] is not None:
            return subset_length_dp[index][prev_column]

        # 3. Take the current value if it extends the divisible chain.
        take: int = 0
        if prev_index == -1 or nums[index] % nums[prev_index] == 0:
            take = 1 + find_largest_divisible_subset(index=index + 1, prev_index=index)

        # 4. Try skipping, then cache and return the better length.
        not_take: int = find_largest_divisible_subset(
            index=index + 1, prev_index=prev_index
        )
        subset_length_dp[index][prev_column] = max(take, not_take)

        return subset_length_dp[index][prev_column]

    # 2. Start at index zero with no previous pick.
    return find_largest_divisible_subset(index=0, prev_index=-1)


def largest_divisible_subset_tabulation(nums: list[int]) -> int:
    """Return the size of the largest pairwise divisible subset.

    Args:
        nums: A nonempty list of distinct positive integers.

    Returns:
        The maximum number of values you can pick so that one value
        in every pair divides the other.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Use sorted(nums) to create a new list with divisors before
           their larger multiples. Assigning it to nums changes the
           local name and preserves the caller's list order.
        2. Build a table where row index is the position you're looking
           at and column prev_index + 1 represents the position you
           last picked. Column zero means nothing has been picked.
           Each cell counts how many more values you can pick. The
           extra row at size stays zero because no values remain.
        3. Fill the rows backward so the next row is ready. For each
           row, consider every earlier pick, including -1 for no pick.
           Take the current value if nothing was picked or the last
           value divides it. Checking the last pick is enough because
           divisibility is transitive. Taking adds one and makes index
           the last pick, so read row index + 1, column index + 1.
        4. Skipping moves to the next row and keeps the last pick, so
           read column prev_index + 1. Save the larger length in the
           current cell.
        5. Return row zero, column zero to start at the first value
           with nothing picked yet.

    Time Complexity:
        O(n^2), where n is the number of values. Initializing and
        filling the table dominate the sorting cost.

    Space Complexity:
        O(n^2) auxiliary space, excluding the input. The table
        dominates the O(n) space used by the sorted copy.
    """
    size: int = len(nums)
    # 1. Sort a copy so the caller's list keeps its order.
    nums = sorted(nums)
    # 2. Allocate the table with a zero base-case row.
    subset_length_dp: list[list[int]] = [[0] * (size + 1) for _ in range(size + 1)]

    # 3. Work backward and take the value if it extends the chain.
    for index in range(size - 1, -1, -1):
        for prev_index in range(index - 1, -2, -1):
            take: int = 0
            if prev_index == -1 or nums[index] % nums[prev_index] == 0:
                take = 1 + subset_length_dp[index + 1][index + 1]

            # 4. Compare taking with skipping and save the better length.
            not_take: int = subset_length_dp[index + 1][prev_index + 1]
            subset_length_dp[index][prev_index + 1] = max(take, not_take)

    # 5. Read the result with no previous pick.
    return subset_length_dp[0][0]


def largest_divisible_subset_tabulation_space_optimized(nums: list[int]) -> int:
    """Return the size of the largest pairwise divisible subset.

    Args:
        nums: A nonempty list of distinct positive integers.

    Returns:
        The maximum number of values you can pick so that one value
        in every pair divides the other.

    Approach:
        Bottom-up dynamic programming with two reusable rows.

        1. Sort a copy so smaller divisors come before their multiples.
           Assigning sorted(nums) to the local name nums preserves the
           caller's list order.
        2. Allocate two rows for the current and next positions. Each
           entry counts how many more values you can pick. The column
           is prev_index + 1, so column zero means no previous pick.
           The next row starts at zero for the end of the list.
        3. Work backward through the positions. Take the current value
           if nothing was picked or the last pick divides it. Checking
           just the last pick works because divisibility is transitive.
           Taking adds one and makes index the last pick, so read
           next_row[index + 1].
        4. To skip, keep the last picked index and read
           next_row[prev_index + 1]. Save the better length in
           current_row[prev_index + 1].
        5. Swap the rows when finished with a position. The completed
           row becomes next_row for the preceding position, and the
           old next_row is reused for writes.
        6. Return next_row[0], the answer at the first position with
           nothing picked yet.

    Time Complexity:
        O(n^2), where n is the number of values. Each psosition checks
        all earlier positions, which dominates the sorting cost.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The two reusable
        rows and the sorted copy each grow with the input length.
    """
    # 1. Sort a copy so the caller's list keeps its order.
    size: int = len(nums)
    nums = sorted(nums)
    # 2. Allocate the two rows and initialize the zero base case.
    next_row: list[int] = [0] * (size + 1)
    current_row: list[int] = [0] * (size + 1)

    # 3. Work backward and take values that extend the chain.
    for index in range(size - 1, -1, -1):
        for prev_index in range(index - 1, -2, -1):
            take: int = 0
            if prev_index == -1 or nums[index] % nums[prev_index] == 0:
                take = 1 + next_row[index + 1]

            # 4. Compare taking with skipping and store the better length.
            not_take: int = next_row[prev_index + 1]
            current_row[prev_index + 1] = max(take, not_take)

        # 5. Make the completed row available to the preceding position.
        next_row, current_row = (
            current_row,
            next_row,
        )

    # 6. Read the answer for no previous pick at the first position.
    return next_row[0]


def largest_divisible_subset_tabulation_1d(nums: list[int]) -> int:
    """Return the size of the largest pairwise divisible subset.

    Args:
        nums: A nonempty list of distinct positive integers.

    Returns:
        The maximum number of values you can pick so that one value
        in every pair divides the other.

    Approach:
        Bottom-up dynamic programming with a one-dimensional table.

        1. Sort a copy so smaller divisors come before their multiples.
           Assigning sorted(nums) to the local name nums preserves the
           caller's list order.
        2. Set every table entry to one. subset_length_dp[index] is the
           best length ending at nums[index], and each value forms a
           valid subset on its own.
        3. Walk left to right so each earlier length is ready. When
           nums[prev_index] divides nums[index], try extending the
           chain ending at prev_index by one. Divisibility is transitive,
           so every earlier value in that chain divides nums[index] too.
           For [2, 4, 8], the length ending at 4 is two. Appending 8
           makes it three. Both the list and table use the same indices.
        4. Track the largest length across all ending positions and
           return it. The best chain can end before the last value.

    Time Complexity:
        O(n^2), where n is the number of values. Each position
        checks all earlier positions, which dominates the sorting cost.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The sorted copy
        and the table each hold one entry per input value.
    """
    size: int = len(nums)
    # 1. Sort a copy so the caller's list keeps its order.
    nums = sorted(nums)
    # 2. Start with a length-one subset at each position.
    subset_length_dp: list[int] = [1] * size
    max_length: int = 1

    # 3. Extend the best chain from an earlier divisor.
    for index in range(size):
        for prev_index in range(index):
            if nums[index] % nums[prev_index] == 0:
                subset_length_dp[index] = max(
                    1 + subset_length_dp[prev_index], subset_length_dp[index]
                )
        # 4. Keep the best length across all ending positions.
        max_length = max(max_length, subset_length_dp[index])

    return max_length


def largest_divisible_subset_tabulation_1d_reconstruct(nums: list[int]) -> list[int]:
    """Return one largest pairwise divisible subset in ascending order.

    Args:
        nums: A nonempty list of distinct positive integers.

    Returns:
        One maximum-size subset in which one value in every pair
        divides the other. If several subsets tie, return one of them.

    Approach:
        Bottom-up dynamic programming with predecessor tracking.

        1. Sort a copy so smaller divisors come before their multiples.
           Assigning sorted(nums) to the local name nums preserves the
           caller's list order.
        2. Give each position a length of one and make its predecessor
           point to itself. Each number forms a valid subset on its own.
        3. Work left to right. If an earlier number divides the current
           number and extending its chain improves the length, save the
           new length and the earlier index. Divisibility is transitive,
           so every value in the earlier chain divides the new value too.
        4. Track the ending index of the longest chain found. Start at
           index zero so a length-one chain has a valid endpoint.
        5. Follow predecessors backward from the best endpoint until an
           index points to itself. Include that value once. For [2, 4, 8],
           this collects [8, 4, 2]. Reverse the list to return [2, 4, 8].

    Time Complexity:
        O(n^2), where n is the number of values. Each position checks
        all earlier positions, which dominates sorting and reconstruction.

    Space Complexity:
        O(n) auxiliary space, excluding the input and returned subset.
        The sorted copy and the two tables each have one entry per value.
    """
    size: int = len(nums)
    # 1. Sort a copy so the caller's list keeps its order.
    nums = sorted(nums)
    # 2. Start each chain with one value and a self-pointer.
    subset_length_dp: list[int] = [1] * size
    subset_index_dp: list[int] = list(range(size))
    max_length: int = 1
    max_index: int = 0

    # 3. Extend earlier chains and record the predecessor on improvement.
    for index in range(size):
        for prev_index in range(index):
            if (
                nums[index] % nums[prev_index] == 0
                and 1 + subset_length_dp[prev_index] > subset_length_dp[index]
            ):
                subset_length_dp[index] = 1 + subset_length_dp[prev_index]
                subset_index_dp[index] = prev_index

        # 4. Remember where the longest chain ends.
        if max_length < subset_length_dp[index]:
            max_length = subset_length_dp[index]
            max_index = index

    # 5. Follow predecessors, then reverse the collected values.
    result: list[int] = []

    while subset_index_dp[max_index] != max_index:
        result.append(nums[max_index])
        max_index = subset_index_dp[max_index]

    result.append(nums[max_index])
    result.reverse()
    return result


def solve() -> None:
    nums = [1, 16, 7, 8, 4]
    expected = 4
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum value in a singleton.
    nums = [1]
    expected = 1
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum value in a singleton.
    nums = [2_000_000_000]
    expected = 1
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No pair divides evenly.
    nums = [5, 7, 11]
    expected = 1
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All values form a chain after sorting.
    nums = [27, 3, 9, 81]
    expected = 4
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Either of two chains reaches the same length.
    nums = [2, 3, 6, 12]
    expected = 3
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest chain starts after the smallest value.
    nums = [2, 3, 9, 27]
    expected = 3
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # An eligible value can be skipped for a longer chain.
    nums = [1, 2, 3, 9, 27]
    expected = 4
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest chain ends before the largest value.
    nums = [2, 4, 8, 17]
    expected = 3
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest chain omits both ends of the sorted input.
    nums = [2, 3, 9, 27, 29]
    expected = 3
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The chain spans both value bounds.
    nums = [2_000_000_000, 10, 1]
    expected = 3
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A longer chain of powers of two.
    nums = [2**exponent for exponent in range(16)]
    expected = 16
    result = largest_divisible_subset_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip 2 to find the longer chain [1, 3, 9, 27].
    nums = [27, 2, 9, 1, 3]
    expected = 4
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Original example.
    nums = [1, 16, 7, 8, 4]
    expected = 4
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single minimum value.
    nums = [1]
    expected = 1
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single maximum value.
    nums = [2_000_000_000]
    expected = 1
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No divisible pair.
    nums = [5, 7, 11]
    expected = 1
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the entire unsorted chain.
    nums = [27, 3, 9, 81]
    expected = 4
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two chains tie for longest.
    nums = [2, 3, 6, 12]
    expected = 3
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the smallest value.
    nums = [2, 3, 9, 27]
    expected = 3
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the largest value.
    nums = [2, 4, 8, 17]
    expected = 3
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both ends of the sorted input.
    nums = [2, 3, 9, 27, 29]
    expected = 3
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both value bounds in one chain.
    nums = [2_000_000_000, 10, 1]
    expected = 3
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reuse states on a larger input with a known maximum chain.
    nums = list(range(450, 0, -1))
    expected = 9
    result = largest_divisible_subset_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip 2 to find the longer chain [1, 3, 9, 27].
    nums = [27, 2, 9, 1, 3]
    expected = 4
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Original example.
    nums = [1, 16, 7, 8, 4]
    expected = 4
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single minimum value.
    nums = [1]
    expected = 1
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single maximum value.
    nums = [2_000_000_000]
    expected = 1
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No divisible pair.
    nums = [5, 7, 11]
    expected = 1
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the entire unsorted chain.
    nums = [27, 3, 9, 81]
    expected = 4
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two chains tie for longest.
    nums = [2, 3, 6, 12]
    expected = 3
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the smallest value.
    nums = [2, 3, 9, 27]
    expected = 3
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the largest value.
    nums = [2, 4, 8, 17]
    expected = 3
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both ends of the sorted input.
    nums = [2, 3, 9, 27, 29]
    expected = 3
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both value bounds in one chain.
    nums = [2_000_000_000, 10, 1]
    expected = 3
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum number of distinct values.
    nums = list(range(1_000, 0, -1))
    expected = 10
    result = largest_divisible_subset_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip 2 to find the longer chain [1, 3, 9, 27].
    nums = [27, 2, 9, 1, 3]
    expected = 4
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Original example.
    nums = [1, 16, 7, 8, 4]
    expected = 4
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single minimum value.
    nums = [1]
    expected = 1
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single maximum value.
    nums = [2_000_000_000]
    expected = 1
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No divisible pair.
    nums = [5, 7, 11]
    expected = 1
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the entire unsorted chain.
    nums = [27, 3, 9, 81]
    expected = 4
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two chains tie for longest.
    nums = [2, 3, 6, 12]
    expected = 3
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the smallest value.
    nums = [2, 3, 9, 27]
    expected = 3
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the largest value.
    nums = [2, 4, 8, 17]
    expected = 3
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both ends of the sorted input.
    nums = [2, 3, 9, 27, 29]
    expected = 3
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both value bounds in one chain.
    nums = [2_000_000_000, 10, 1]
    expected = 3
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum number of distinct values.
    nums = list(range(1_000, 0, -1))
    expected = 10
    result = largest_divisible_subset_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find the chain [1, 4, 8, 16] in an unsorted input.
    nums = [1, 16, 7, 8, 4]
    expected = 4
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip 2 to find the longer chain [1, 3, 9, 27].
    nums = [27, 2, 9, 1, 3]
    expected = 4
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single minimum value.
    nums = [1]
    expected = 1
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single maximum value.
    nums = [2_000_000_000]
    expected = 1
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No divisible pair.
    nums = [5, 7, 11]
    expected = 1
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the entire unsorted chain.
    nums = [27, 3, 9, 81]
    expected = 4
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two chains tie for longest.
    nums = [2, 3, 6, 12]
    expected = 3
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the smallest value.
    nums = [2, 3, 9, 27]
    expected = 3
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the largest value.
    nums = [2, 4, 8, 17]
    expected = 3
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both ends of the sorted input.
    nums = [2, 3, 9, 27, 29]
    expected = 3
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both value bounds in one chain.
    nums = [2_000_000_000, 10, 1]
    expected = 3
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use the maximum number of distinct values.
    nums = list(range(1_000, 0, -1))
    expected = 10
    result = largest_divisible_subset_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reconstruct the largest divisible subset from an unsorted input.
    nums = [1, 16, 7, 8, 4]
    expected = [1, 4, 8, 16]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A singleton at the minimum value.
    nums = [1]
    expected = [1]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A singleton at the maximum value.
    nums = [2_000_000_000]
    expected = [2_000_000_000]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Any singleton is valid when no pair divides evenly.
    nums = [5, 7, 11]
    expected = ([5], [7], [11])
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) in expected, f"Expected one of {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use every value in an unsorted divisible chain.
    nums = [27, 3, 9, 81]
    expected = [3, 9, 27, 81]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Accept either longest chain when two chains tie.
    nums = [2, 3, 6, 12]
    expected = ([2, 6, 12], [3, 6, 12])
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) in expected, f"Expected one of {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the smallest value to find the longest chain.
    nums = [2, 3, 9, 27]
    expected = [3, 9, 27]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest chain ends before the largest value.
    nums = [2, 4, 8, 17]
    expected = [2, 4, 8]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both ends of the sorted input.
    nums = [2, 3, 9, 27, 29]
    expected = [3, 9, 27]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Replace the predecessor when a later divisor gives a longer chain.
    nums = [2, 3, 9, 18]
    expected = [3, 9, 18]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reconstruct a chain that uses both value bounds.
    nums = [2_000_000_000, 10, 1]
    expected = [1, 10, 2_000_000_000]
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    assert sorted(result) == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Any longest divisible chain is valid at the 1,000-element limit.
    nums = list(range(1_000, 0, -1))
    expected = 10
    result = largest_divisible_subset_tabulation_1d_reconstruct(nums)
    ordered = sorted(result)
    assert len(set(result)) == len(result) == expected, f"Expected {expected} distinct values, got {result}"
    assert set(result).issubset(nums), f"Expected values from the input, got {result}"
    assert all(larger % smaller == 0 for smaller, larger in zip(ordered, ordered[1:])), (
        f"Expected a divisible chain, got {result}"
    )
    print(f"Expected: a divisible subset of length {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
