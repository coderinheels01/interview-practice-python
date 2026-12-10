"""DP 47. Number of Longest Increasing Subsequences

Problem Statement:
    Given a list of integers, count the strictly increasing subsequences
    that have the maximum possible length. You may skip elements, but
    the selected elements must keep their original order. Subsequences
    that select different positions count separately, even if their
    values are identical.

Constraints (takeUforward practice version):
    1 <= len(nums) <= 1_000
    -1_000_000 <= nums[i] <= 1_000_000

Original Examples:
    1. Input: nums = [1, 3, 5, 4, 7]
       Output: 2
       The two length-four subsequences are [1, 3, 5, 7] and [1, 3, 4, 7].

    2. Input: nums = [2, 2, 2, 2, 2]
       Output: 5
       The longest length is one, and each position gives one choice.

Added Practice Examples:
    1. Input: nums = [-3, -1, 0, 2]
       Output: 1
       The whole list is strictly increasing, so there is one longest choice.

    2. Input: nums = [1, 1, 2, 2]
       Output: 4
       Pick either occurrence of 1 and either occurrence of 2.

    3. Input: nums = [1, 2, 4, 3]
       Output: 2
       The longest subsequences end at different positions: [1, 2, 4]
       and [1, 2, 3].

Sources:
    https://www.youtube.com/watch?v=cKVl1TFdNXg
    https://takeuforward.org/practice/dsa/number-of-longest-increasing-subsequences
"""


def number_of_longest_increasing_subsequences(nums: list[int]) -> int:
    """Count the longest strictly increasing subsequences.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The number of subsequences that reach the maximum length.
        Choices using different positions count separately.

    The function reads nums without modifying it.

    Approach:
        Bottom-up dynamic programming with lengths and counts.

        1. For each index, store the best length ending there in lis_dp
           and the number of ways to reach that length in count_dp.
           Both start at one because each element forms one subsequence
           of length one on its own.
        2. Scan left to right. If an earlier value is smaller, you can
           append the current value to its subsequences. If this gives
           a longer length, replace the current length and copy the
           earlier count. The old count was for a shorter length.
        3. If the new length ties the current best, add the full count
           from the earlier position. For [1, 1, 2, 2, 3], each 2 ends
           two chains, so the two predecessors contribute 2 + 2 = 4
           chains ending at 3.
        4. Track the greatest length across all ending positions.
        5. Sum counts only at positions whose length equals that
           maximum. For [1, 2, 4, 3], one longest subsequence ends at
           4 and another ends at 3. Each subsequence has exactly one
           ending index, so summing counts both once.

    Time Complexity:
        O(n^2), where n is the number of elements. Each position checks
        all earlier positions, and the final sum scans the arrays once.

    Space Complexity:
        O(n) auxiliary space, excluding the input. Two arrays store
        the best length and its count at each position.
    """
    # 1. Each element forms one length-one subsequence.
    size: int = len(nums)
    lis_dp: list[int] = [1] * size
    count_dp: list[int] = [1] * size
    max_length: int = 1

    for index in range(1, size):
        for prev_index in range(index):
            # 2. Replace the length and count when the extension is longer.
            if (
                nums[index] > nums[prev_index]
                and 1 + lis_dp[prev_index] > lis_dp[index]
            ):
                lis_dp[index] = 1 + lis_dp[prev_index]
                count_dp[index] = count_dp[prev_index]
            # 3. Add every way to reach the same best length.
            elif (
                nums[index] > nums[prev_index]
                and 1 + lis_dp[prev_index] == lis_dp[index]
            ):
                count_dp[index] += count_dp[prev_index]

        # 4. Track the greatest length across all ending positions.
        max_length = max(max_length, lis_dp[index])

    # 5. Count all subsequences ending at a position with the maximum length.
    return sum(count for length, count in zip(lis_dp, count_dp) if length == max_length)


def solve() -> None:
    nums = [1, 3, 5, 4, 7]
    expected = 2
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single element at the minimum value.
    nums = [-1_000_000]
    expected = 1
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single element at the maximum value.
    nums = [1_000_000]
    expected = 1
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Each equal value gives a separate length-one subsequence.
    nums = [2, 2, 2, 2, 2]
    expected = 5
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Each element in a decreasing list is a longest subsequence.
    nums = [5, 2, 0, -3]
    expected = 4
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The entire increasing list is the only longest subsequence.
    nums = [-3, -1, 0, 2]
    expected = 1
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Different final positions contribute to the total.
    nums = [1, 2, 4, 3]
    expected = 2
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Both tied predecessors can contribute multiple chains.
    nums = [1, 1, 2, 2, 3]
    expected = 4
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Duplicate choices count separately at both positions.
    nums = [1, 1, 2, 2]
    expected = 4
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A longer candidate replaces the earlier count.
    nums = [2, 1, 3, 4]
    expected = 2
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find the only longest subsequence before the last value.
    nums = [-1_000_000, 0, 1_000_000, -1]
    expected = 1
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip values at both ends to find the only longest subsequence.
    nums = [9, 1, 2, 3, 0]
    expected = 1
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Keep all singleton counts at the maximum input size.
    nums = [0] * 1_000
    expected = 1_000
    result = number_of_longest_increasing_subsequences(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
