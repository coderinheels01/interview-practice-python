"""DP 41. Longest Increasing Subsequence

Problem Statement:
    Given a list of integers, return the length of its longest strictly
    increasing subsequence. You may skip elements, but the ones you
    choose must stay in their original order. Each chosen number must
    be greater than the one before it.

Constraints (takeUforward practice version):
    1 <= len(nums) <= 100_000
    -1_000_000 <= nums[i] <= 1_000_000

Original Examples:
    1. Input: nums = [10, 9, 2, 5, 3, 7, 101, 18]
       Output: 4
       One longest increasing subsequence is [2, 3, 7, 101].

    2. Input: nums = [0, 1, 0, 3, 2, 3]
       Output: 4
       Choose [0, 1, 2, 3] in that order.

Added Practice Examples:
    1. Input: nums = [4, 4, 4]
       Output: 1
       Equal values cannot extend a strictly increasing subsequence.

    2. Input: nums = [5, 2, 0, -3]
       Output: 1
       Every later value is smaller, so choose just one element.

    3. Input: nums = [-4, -2, -3, -1, 0]
       Output: 4
       Choose [-4, -3, -1, 0], skipping -2.

Sources:
    https://www.youtube.com/watch?v=ekcwMsSIzVc
    https://www.youtube.com/watch?v=IFfYfonAFGc&list=PLgUwDviBIf0qUlt5H_kiKYaNSqJ81PMMY&index=43
    https://takeuforward.org/practice/dsa/longest-increasing-subsequence

"""


def longest_increasing_subsequence_recursion(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The maximum number of elements that can be chosen in strictly
        increasing order while preserving their original positions.

    The function reads nums without modifying it. Large inputs within
    the stated constraints are impractical for exhaustive recursion and
    can exceed Python's default recursion limit.

    Approach:
        Exhaustive recursion.

        1. Start at index 0 with prev_index set to -1 to represent
           that you have yet to choose an element. Each call finds how
           many more elements can be chosen from its index onward.
        2. Return zero when the index reaches the end because there
           are no elements left to choose.
        3. Take the current element if it is the first choice or is
           strictly greater than the last chosen value. For example,
           after choosing 4, you can take 5. An equal 4 is ineligible.
           Count the chosen element and pass its index as prev_index.
        4. Also try skipping the current element. Advance one position
           while keeping prev_index because the last choice is unchanged.
        5. Return the larger length from taking or skipping.

    Time Complexity:
        O(2^n) in the worst case, where n is the list length. On a
        strictly increasing list, every element can be taken or skipped.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The recursion stack
        grows by one call per position until it reaches the end.
    """
    size: int = len(nums)

    def longest_from(index: int, prev_index: int) -> int:
        # 2. Stop when there are no elements left to choose.
        if index >= size:
            return 0

        # 3. Take the current element if it extends the subsequence.
        take: int = 0
        if prev_index == -1 or nums[index] >= nums[prev_index]:
            take = 1 + longest_from(index=index + 1, prev_index=index)

        # 4. Skip the current element and keep the last chosen index.
        not_take = longest_from(index=index + 1, prev_index=prev_index)

        # 5. Return the longer of the two choices.
        return max(take, not_take)

    # 1. Start before any element has been chosen.
    return longest_from(index=0, prev_index=-1)


def longest_increasing_subsequence_memoization(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The maximum number of elements that can be chosen in strictly
        increasing order while preserving their original positions.

    The function reads nums without modifying it. The quadratic cache
    is impractical at the maximum input size, and long inputs can
    exceed Python's default recursion limit.

    Approach:
        Top-down dynamic programming (memoization).

        1. Create a cache for each pair of current index and last
           chosen index. Start entries at None so zero can be cached.
        2. Return zero at the end of the list. Otherwise, use
           prev_index + 1 as the cache column. This maps -1 (no
           previous choice) to column 0 and index 0 to column 1.
           Return the cached length if this state was already computed.
        3. Take the current element if it is the first choice or is
           greater than the last chosen value. Count it and pass its
           original index as the previous choice for the next call.
        4. Try skipping the current element with the previous choice
           unchanged. Store the larger of the two lengths in the
           same cache column used for the lookup, then return it.
        5. Start at index zero with prev_index set to -1.

    Time Complexity:
        O(n^2), where n is the number of elements. Initializing the
        cache is quadratic, and each state takes constant work apart
        from recursive calls whose results are reused.

    Space Complexity:
        O(n^2) auxiliary space, excluding the input. The cache uses
        quadratic space, and the recursion stack uses O(n) space.
    """
    # 1. Allocate an empty cache for the index pairs.
    size: int = len(nums)
    lis_dp: list[list[int | None]] = [[None] * size for _ in range(size + 1)]

    def longest_from(index: int, prev_index: int) -> int:
        # 2. Stop at the end or look up the state by its shifted column.
        if index == size:
            return 0

        cache_prev_index = prev_index + 1
        if lis_dp[index][cache_prev_index] is not None:
            return lis_dp[index][cache_prev_index]

        # 3. Try taking the current element if it extends the subsequence.
        take: int = 0

        if prev_index == -1 or nums[index] >= nums[prev_index]:
            take = 1 + longest_from(index=index + 1, prev_index=index)

        # 4. Try skipping, then cache and return the longer result.
        not_take: int = longest_from(index=index + 1, prev_index=prev_index)

        lis_dp[index][cache_prev_index] = max(take, not_take)

        return lis_dp[index][cache_prev_index]

    # 5. Start at index zero with no previous choice.
    return longest_from(index=0, prev_index=-1)


def longest_increasing_subsequence_tabulation(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The maximum number of elements that can be picked in strictly
        increasing order while preserving their original positions.

    The function reads nums without modifying it. The quadratic table
    is impractical at the maximum input size.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Set up the table. The row is index, the position you're
           looking at. The column is prev_index + 1, where prev_index
           is the position you last picked. The extra column lets -1
           (nothing picked yet) map to column 0. Each cell counts how
           many more elements you can pick. Row size stays at zero
           because it represents reaching the end of the list.
        2. Fill the rows backward so row index + 1 is ready. For each
           row, try every previous position from index - 1 down to -1.
        3. Take the current element if nothing was picked yet or
           nums[index] is strictly greater than nums[prev_index].
           Use the original indices to compare values. Taking adds 1
           and makes index the new last pick, so read row index + 1,
           column index + 1. With [4, 7, 9], taking 7 at index 1
           reads lis_dp[2][2]. Row 2 looks at 9, and column 2 records
           that you picked index 1. That cell is 1, so taking gives 2.
        4. Skipping also moves to row index + 1. The last pick stays
           the same, so read column prev_index + 1.
        5. Store the longer result in the current state, at row index
           and column prev_index + 1.
        6. Return lis_dp[0][0], which starts at the first element
           with nothing picked yet.

    Time Complexity:
        O(n^2), where n is the list length. Initializing and filling
        the table each take quadratic time.

    Space Complexity:
        O(n^2) auxiliary space, excluding the input. The table stores
        the lengths for pairs of current and previous positions.
    """
    # 1. Allocate the table with a zero base-case row.
    size: int = len(nums)
    lis_dp: list[list[int]] = [[0] * (size + 1) for _ in range(size + 1)]

    # 2. Fill each row using results from the next row.
    for index in range(size - 1, -1, -1):
        for prev_index in range(index - 1, -2, -1):
            # 3. Taking makes index the last picked position.
            take: int = 0
            if prev_index == -1 or nums[index] > nums[prev_index]:
                take = 1 + lis_dp[index + 1][index + 1]

            # 4. Skipping keeps the last picked position.
            not_take: int = lis_dp[index + 1][prev_index + 1]

            # 5. Store the better result for the current row and column.
            lis_dp[index][prev_index + 1] = max(take, not_take)

    # 6. Start at the first element with nothing picked yet.
    return lis_dp[0][0]


def longest_increasing_subsequence_tabulation_space_optimized(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The maximum number of elements you can pick in strictly
        increasing order while preserving their original positions.

    The function reads nums without modifying it. The quadratic
    runtime is impractical at the maximum input size.

    Approach:
        Bottom-up dynamic programming with two reusable rows.

        1. Allocate two rows because every choice reads from the next
           row. Initially, next_row is all zeros and represents the
           position after the last element, where nothing can be added.
        2. Work backward through nums. index is the position you're
           looking at, and prev_index is the position you last picked.
           Try every earlier position, including -1 for no pick yet.
           Each column stores how many more elements you can add.
           Column prev_index + 1 gives the no-pick state column zero.
        3. Take the current value if there is no previous pick or
           nums[index] is greater than nums[prev_index]. Compare using
           the actual list indices. Taking makes index the last pick,
           so add one to next_row[index + 1]. With [4, 7, 9], taking
           7 at index 1 reads column 2 of the row for 9. That cell
           says you can add one more element, so taking gives two.
        4. If you skip, the last pick stays prev_index, so read
           next_row[prev_column]. Store the larger length in
           current_row[prev_column] for the state you started with.
        5. Swap the rows once the current row is filled. Its results
           become next_row for the preceding position. Reuse the old
           next_row to write that position's results.
        6. Return column zero of the final row, which starts at the
           first element with nothing picked yet.

    Time Complexity:
        O(n^2), where n is the number of elements. Each position
        checks all earlier positions as possible previous picks.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The function
        reuses two rows that each grow with the length of nums.
    """
    # 1. Initialize the reusable rows and the zero base case.
    size: int = len(nums)
    next_row: list[int] = [0] * (size + 1)
    current_row: list[int] = [0] * (size + 1)

    # 2. Work backward and check every possible earlier pick.
    for index in range(size - 1, -1, -1):
        for prev_index in range(index - 1, -2, -1):
            # 3. Taking makes index the last picked position.
            take: int = 0
            prev_column = prev_index + 1
            if prev_index == -1 or nums[index] > nums[prev_index]:
                take = 1 + next_row[index + 1]

            # 4. Compare skipping against taking and save the better length.
            not_take: int = next_row[prev_column]

            current_row[prev_column] = max(take, not_take)

        # 5. Make the completed row available to the preceding position.
        next_row, current_row = current_row, next_row

    # 6. Read the length starting with no previous pick.
    return next_row[0]


def longest_increasing_subsequence_tabulation_1d(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The greatest length of a strictly increasing subsequence.

    The function reads nums without modifying it. The quadratic
    runtime is impractical at the maximum input size.

    Approach:
        Bottom-up dynamic programming with a one-dimensional table.

        1. Set each entry to 1. lis_ending_at_dp[index] is the longest
           length ending at nums[index], and each element can form a
           subsequence on its own.
        2. Walk through nums from left to right. For each index, check
           every earlier prev_index. The lengths ending at those
           earlier positions have already been computed.
        3. If nums[prev_index] is smaller than nums[index], extend the
           earlier subsequence by one and keep the best length found.
           Both nums and the table use the same indices. For [4, 7, 9],
           when 9 checks 7 at prev_index 1, it reads length 2 from
           lis_ending_at_dp[1] and can extend it to 3.
        4. Update the overall best length after checking all earlier
           positions. The longest subsequence can end anywhere.
        5. Return the best length found.

    Time Complexity:
        O(n^2), where n is the list length. Each position checks all
        earlier positions.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The table stores
        one length per element.
    """
    # 1. Start with a length-one subsequence at each position.
    size: int = len(nums)
    lis_ending_at_dp: list[int] = [1] * size
    max_length: int = 1
    # 2. Check each possible earlier ending position.
    for index in range(size):
        for prev_index in range(index):
            # 3. Extend the earlier subsequence if the value increases.
            if nums[index] > nums[prev_index]:
                lis_ending_at_dp[index] = max(
                    1 + lis_ending_at_dp[prev_index], lis_ending_at_dp[index]
                )

        # 4. Track the best length across all ending positions.
        max_length = max(max_length, lis_ending_at_dp[index])

    # 5. Return the best length from any ending position.
    return max_length


def longest_increasing_subsequence_tabulation_reconstruct(nums: list[int]) -> list[int]:
    """Return one longest strictly increasing subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The values in one longest strictly increasing subsequence,
        in their original order.

    The function prints the reconstructed list and leaves nums unchanged.
    The quadratic runtime is impractical at the maximum input size.

    Approach:
        Bottom-up dynamic programming with predecessor tracking.

        1. Give every position a length of one and make its predecessor
           point to itself. Each value can start a subsequence on its own.
        2. Walk left to right. If an earlier value is smaller and
           extending its subsequence gives a longer result, save the
           new length and the earlier index as the predecessor.
           The length and predecessor both use the original list indices.
        3. Track where the longest subsequence ends. Start with index
           zero so a length-one subsequence always has a valid endpoint.
        4. Follow the predecessor indices backward from that endpoint.
           For [4, 7, 9], this collects 9 and 7 before reaching 4.
           Index zero points to itself, so append 4 once and stop.
        5. Reverse the collected values to restore their original order,
           then print and return the resulting list.

    Time Complexity:
        O(n^2), where n is the number of elements. Each position
        checks all earlier positions.

    Space Complexity:
        O(n) auxiliary space, excluding the input and returned list.
        The length and predecessor arrays each hold one entry per element.
    """
    # 1. Each position starts a length-one subsequence.
    size: int = len(nums)
    lis_ending_at_dp: list[int] = [1] * size
    lis_prev_index_dp: list[int] = list(range(size))
    max_length: int = 1
    max_index: int = 0

    # 2. Save the predecessor whenever an earlier value improves the length.
    for index in range(size):
        for prev_index in range(index):
            if (
                nums[index] > nums[prev_index]
                and 1 + lis_ending_at_dp[prev_index] > lis_ending_at_dp[index]
            ):
                lis_ending_at_dp[index] = 1 + lis_ending_at_dp[prev_index]
                lis_prev_index_dp[index] = prev_index

        # 3. Track the endpoint of the longest subsequence found.
        if lis_ending_at_dp[index] > max_length:
            max_length = lis_ending_at_dp[index]
            max_index = index

    # 4. Follow predecessors and include the first value at the self-pointer.
    result: list[int] = []

    while lis_prev_index_dp[max_index] != max_index:
        result.append(nums[max_index])
        max_index = lis_prev_index_dp[max_index]

    result.append(nums[max_index])
    # 5. Restore the original order.
    result.reverse()
    # print(f"lis_prev_index_dp {lis_prev_index_dp}")
    print(f"result {result}")

    return result


def solve() -> None:
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    expected = 4
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single minimum value.
    nums = [-1_000_000]
    expected = 1
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single maximum value.
    nums = [1_000_000]
    expected = 1
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Already increasing with both value bounds.
    nums = [-1_000_000, -3, 0, 1_000_000]
    expected = 4
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing values.
    nums = [5, 2, 0, -3]
    expected = 1
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal values cannot extend the subsequence.
    nums = [4, 4, 4]
    expected = 1
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip duplicates and a larger value to get a longer subsequence.
    nums = [0, 1, 0, 3, 2, 3]
    expected = 4
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose a subsequence entirely below zero.
    nums = [-5, -2, -4, -3, -1]
    expected = 4
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence ends before the final value.
    nums = [1, 2, 3, 4, -1]
    expected = 4
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both the first and last values.
    nums = [9, 1, 2, 3, 0]
    expected = 3
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Exercise both recursive choices on a longer increasing input.
    nums = list(range(16))
    expected = 16
    result = longest_increasing_subsequence_recursion(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip repeated values to build a strictly increasing subsequence.
    nums = [0, 1, 0, 3, 2, 3]
    expected = 4
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single minimum value.
    nums = [-1_000_000]
    expected = 1
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single maximum value.
    nums = [1_000_000]
    expected = 1
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Already increasing across both value bounds.
    nums = [-1_000_000, -3, 0, 1_000_000]
    expected = 4
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing values.
    nums = [5, 2, 0, -3]
    expected = 1
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All values are equal.
    nums = [4, 4, 4]
    expected = 1
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose among duplicates in a mixed list.
    nums = [2, 2, 1, 1, 3, 3, 4, 4]
    expected = 3
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence stays below zero.
    nums = [-5, -2, -4, -3, -1]
    expected = 4
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence ends before the final value.
    nums = [1, 2, 3, 4, -1]
    expected = 4
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both the first and last values.
    nums = [9, 1, 2, 3, 0]
    expected = 3
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use a subsequence that starts late and ends at the last value.
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    expected = 4
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reuse overlapping states across 450 elements.
    nums = list(range(450))
    expected = 450
    result = longest_increasing_subsequence_memoization(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip duplicate and out-of-order values to obtain [0, 1, 2, 3].
    nums = [0, 1, 0, 3, 2, 3]
    expected = 4
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find a length-four subsequence in the first original example.
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    expected = 4
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single minimum value forms a subsequence.
    nums = [-1_000_000]
    expected = 1
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single maximum value forms a subsequence.
    nums = [1_000_000]
    expected = 1
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take every value in an increasing list across both value bounds.
    nums = [-1_000_000, -3, 0, 1_000_000]
    expected = 4
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A decreasing list has no increasing pair.
    nums = [5, 2, 0, -3]
    expected = 1
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal values cannot extend the subsequence.
    nums = [4, 4, 4]
    expected = 1
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip repeated values in a mixed list.
    nums = [2, 2, 1, 1, 3, 3, 4, 4]
    expected = 3
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose a subsequence entirely below zero.
    nums = [-5, -2, -4, -3, -1]
    expected = 4
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the longest subsequence at the beginning.
    nums = [1, 2, 3, 4, -1]
    expected = 4
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both the first and last values.
    nums = [9, 1, 2, 3, 0]
    expected = 3
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take the longest subsequence at the end.
    nums = [9, 1, 2, 3, 4]
    expected = 4
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Fill the table for 1,000 increasing values.
    nums = list(range(1_000))
    expected = 1_000
    result = longest_increasing_subsequence_tabulation(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip duplicate and out-of-order values to obtain [0, 1, 2, 3].
    nums = [0, 1, 0, 3, 2, 3]
    expected = 4
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find a length-four subsequence in the first original example.
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    expected = 4
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single minimum value forms a subsequence.
    nums = [-1_000_000]
    expected = 1
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single maximum value forms a subsequence.
    nums = [1_000_000]
    expected = 1
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take all values in an increasing list across both bounds.
    nums = [-1_000_000, -3, 0, 1_000_000]
    expected = 4
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A decreasing list has no increasing pair.
    nums = [5, 2, 0, -3]
    expected = 1
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal values cannot extend the subsequence.
    nums = [4, 4, 4]
    expected = 1
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip repeated values in a mixed list.
    nums = [2, 2, 1, 1, 3, 3, 4, 4]
    expected = 3
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose a subsequence entirely below zero.
    nums = [-5, -2, -4, -3, -1]
    expected = 4
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence ends before the final value.
    nums = [1, 2, 3, 4, -1]
    expected = 4
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both the first and last values.
    nums = [9, 1, 2, 3, 0]
    expected = 3
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence starts after the first value and ends at the last.
    nums = [9, 1, 2, 3, 4]
    expected = 4
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reuse the two rows across a longer increasing list.
    nums = list(range(2_000))
    expected = 2_000
    result = longest_increasing_subsequence_tabulation_space_optimized(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Pick [0, 1, 2, 3] while skipping duplicate and out-of-order values.
    nums = [0, 1, 0, 3, 2, 3]
    expected = 4
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find a length-four subsequence in the first original example.
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    expected = 4
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single minimum value forms a subsequence.
    nums = [-1_000_000]
    expected = 1
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single maximum value forms a subsequence.
    nums = [1_000_000]
    expected = 1
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take all values in an increasing list across both bounds.
    nums = [-1_000_000, -3, 0, 1_000_000]
    expected = 4
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A decreasing list has no increasing pair.
    nums = [5, 2, 0, -3]
    expected = 1
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal values cannot extend the subsequence.
    nums = [4, 4, 4]
    expected = 1
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip repeated values in a mixed list.
    nums = [2, 2, 1, 1, 3, 3, 4, 4]
    expected = 3
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose a subsequence entirely below zero.
    nums = [-5, -2, -4, -3, -1]
    expected = 4
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence ends before the final value.
    nums = [1, 2, 3, 4, -1]
    expected = 4
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip both the first and last values.
    nums = [9, 1, 2, 3, 0]
    expected = 3
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence starts after the first value and ends at the last.
    nums = [9, 1, 2, 3, 4]
    expected = 4
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Extend subsequences across a longer increasing list.
    nums = list(range(2_000))
    expected = 2_000
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Extend the subsequence ending at index zero.
    nums = [1, 2]
    expected = 2
    result = longest_increasing_subsequence_tabulation_1d(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reconstruct the LIS among repeated and out-of-order values.
    nums = [0, 1, 0, 3, 2, 3]
    expected = [0, 1, 2, 3]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reconstruct a single minimum value.
    nums = [-1_000_000]
    expected = [-1_000_000]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reconstruct a single maximum value.
    nums = [1_000_000]
    expected = [1_000_000]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take every element across both value bounds.
    nums = [-1_000_000, -3, 0, 1_000_000]
    expected = nums
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Any single element is valid when the input decreases.
    nums = [5, 2, 0, -3]
    expected = ([5], [2], [0], [-3])
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result in expected, f"Expected one of {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal values cannot extend the subsequence.
    nums = [4, 4, 4]
    expected = [4]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip repeated values and reconstruct the full chain.
    nums = [2, 2, 1, 1, 3, 3, 4, 4]
    expected = ([1, 3, 4], [2, 3, 4])
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result in expected, f"Expected one of {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reconstruct a subsequence entirely below zero.
    nums = [-5, -2, -4, -3, -1]
    expected = [-5, -4, -3, -1]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best subsequence ends before the last element.
    nums = [1, 2, 3, 4, -1]
    expected = [1, 2, 3, 4]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The best subsequence skips both ends.
    nums = [9, 1, 2, 3, 0]
    expected = [1, 2, 3]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Keep a better predecessor when a later candidate is shorter.
    nums = [1, 3, 0, 4]
    expected = [1, 3, 4]
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Either longest subsequence is valid when predecessors tie.
    nums = [1, 3, 2, 4]
    expected = ([1, 3, 4], [1, 2, 4])
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result in expected, f"Expected one of {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reconstruct a longer chain of predecessors.
    nums = list(range(2_000))
    expected = nums
    result = longest_increasing_subsequence_tabulation_reconstruct(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
