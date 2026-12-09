"""DP 43. Longest Increasing Subsequence with Binary Search

Problem Statement:
    Given a list of integers, return the length of its longest strictly
    increasing subsequence. A subsequence can skip elements and must keep
    the remaining elements in their original order. Every chosen value
    after the first must be greater than the preceding chosen value.

Constraints (takeUforward practice version):
    1 <= len(nums) <= 100_000
    -1_000_000 <= nums[i] <= 1_000_000

Original Examples:
    1. Input: nums = [10, 9, 2, 5, 3, 7, 101, 18]
       Output: 4
       One longest increasing subsequence is [2, 3, 7, 101].

    2. Input: nums = [0, 1, 0, 3, 2, 3]
       Output: 4
       One longest increasing subsequence is [0, 1, 2, 3].

Added Practice Examples:
    1. Input: nums = [2, 6, 3, 4, 5]
       Output: 4
       Skip 6 and choose [2, 3, 4, 5].

    2. Input: nums = [2, 2, 2, 2]
       Output: 1
       An equal value cannot extend a strictly increasing subsequence.

    3. Input: nums = [-5, -2, -4, -3, -1]
       Output: 4
       Choose [-5, -4, -3, -1] in their original order.

Sources:
    https://www.youtube.com/watch?v=on2hvxBXJH4
    https://takeuforward.org/practice/dsa/longest-increasing-subsequence
"""

from bisect import bisect_left


def longest_increasing_subsequence_binary_search(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The longest strictly increasing subsequence length.

    The function reads nums without modifying it.

    Approach:
        Binary search with a list of minimum ending values.

        1. Start result with the first number. Each entry result[i]
           holds the smallest ending value found for an increasing
           subsequence of length i + 1.
        2. Scan the remaining numbers from left to right. If the
           current number is larger than the last entry, append it.
           This extends the longest length found so far by one.
        3. Otherwise, use bisect_left to find the first entry greater
           than or equal to the current number and replace it. For
           example, 3 replaces 6 in [2, 6], leaving [2, 3]. A smaller
           ending value is easier to extend, so a later 4 can be
           appended. An equal value replaces its match and keeps
           the length unchanged.
        4. Return the length of result. Its entries track the best
           endings for different lengths and can come from different
           subsequences.

    Time Complexity:
        O(n log n) in the worst case, where n is the number of
        elements. Each element is appended or uses a binary search.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The list of ending
        values can grow to n entries when the input is increasing.
    """
    # 1. Start with the first value as the ending for length one.
    size: int = len(nums)
    result: list[int] = [nums[0]]

    for index in range(1, size):
        # 2. Append when the current value extends the longest length.
        if result[-1] < nums[index]:
            result.append(nums[index])
        else:
            # 3. Replace the first ending value greater than or equal to this value.
            insertion_index: int = bisect_left(result, nums[index])
            result[insertion_index] = nums[index]

    # 4. Read the longest length from the number of stored endings.
    return len(result)


def solve() -> None:
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Handle duplicates in the second original example.
    nums = [0, 1, 0, 3, 2, 3]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single minimum value has length one.
    nums = [-1_000_000]
    expected = 1
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single maximum value has length one.
    nums = [1_000_000]
    expected = 1
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both value bounds in an increasing subsequence.
    nums = [-1_000_000, -1, 0, 1_000_000]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated values cannot extend a strictly increasing subsequence.
    nums = [2, 2, 2, 2]
    expected = 1
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A decreasing input repeatedly replaces the first tail.
    nums = [5, 2, 0, -3]
    expected = 1
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Replace a middle tail to allow a later extension.
    nums = [1, 5, 8, 3, 4, 6]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Replace the last tail before extending.
    nums = [2, 6, 3, 4, 5]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find a subsequence entirely below zero.
    nums = [-5, -2, -4, -3, -1]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence occurs at the beginning.
    nums = [1, 2, 3, 4, -1]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence occurs in the middle.
    nums = [9, 1, 2, 3, 0]
    expected = 3
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # The longest subsequence occurs at the end.
    nums = [9, 1, 2, 3, 4]
    expected = 4
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Take every value at the maximum input size.
    nums = list(range(100_000))
    expected = 100_000
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use binary search on replacements at the maximum input size.
    nums = list(range(50_000, 100_000)) + list(range(50_000))
    expected = 50_000
    result = longest_increasing_subsequence_binary_search(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
