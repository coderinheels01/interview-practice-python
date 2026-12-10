"""DP 46. Longest Bitonic Subsequence

Problem Statement:
    Given a list of integers, return the length of its longest bitonic
    subsequence. You may skip elements while keeping the chosen values
    in their original order. A bitonic subsequence rises strictly to a
    peak and then falls strictly. The peak may be the first or last
    chosen value, so strictly decreasing and strictly increasing
    subsequences are also valid.

Constraints (takeUforward practice version):
    1 <= len(nums) <= 1_000
    -1_000_000 <= nums[i] <= 1_000_000

Original Examples:
    1. Input: nums = [5, 1, 4, 2, 3, 6, 8, 7]
       Output: 6
       Choose [1, 2, 3, 6, 8, 7], which peaks at 8.

    2. Input: nums = [10, 20, 30, 40, 50, 40, 30, 20]
       Output: 8
       Every value can be used, with 50 as the peak.

Added Practice Examples:
    1. Input: nums = [-3, -1, 0, 2]
       Output: 4
       The whole list rises strictly, with the peak at the end.

    2. Input: nums = [8, 5, 2, -1]
       Output: 4
       The whole list falls strictly, with the peak at the start.

    3. Input: nums = [1, 4, 4, 2]
       Output: 3
       Choose [1, 4, 2]. Using both copies of 4 would create a tie.

Sources:
    https://www.youtube.com/watch?v=y4vN0WNdrlg
    https://takeuforward.org/practice/dsa/longest-bitonic-subsequence
"""


def longest_bitonic_subsequence(nums: list[int]) -> int:
    """Return the length of the longest bitonic subsequence.

    Args:
        nums: A nonempty list of integers in their original order.

    Returns:
        The maximum length of a subsequence that rises strictly to a
        peak and then falls strictly. Either side of the peak may be empty.

    The function reads nums without modifying it.

    Approach:
        Bottom-up dynamic programming with increasing and decreasing subsequences.

        1. Set both DP arrays to one at every position. Each element
           forms a subsequence of length one on its own.
        2. Work left to right. At each index, check smaller values to
           its left and try extending their increasing subsequences.
           Store the best length ending at the current index.
        3. Work right to left. At each index, check smaller values to
           its right and try placing the current value before their
           decreasing subsequences. Store the best length starting
           at the current index.
        4. After checking all positions to the right, treat the current
           value as the peak. Add its increasing and decreasing lengths,
           then subtract one because both include the peak. For [1, 4, 2],
           the two lengths at 4 are both two, giving 2 + 2 - 1 = 3.
           Check every peak, including the last element, whose decreasing
           length is one. Return the largest combined length.

    Time Complexity:
        O(n^2), where n is the number of elements. Each pass compares
        each position with the positions on one side of it.

    Space Complexity:
        O(n) auxiliary space, excluding the input. Each DP array
        stores one length per element.
    """
    # 1. Start both subsequence lengths at one for every position.
    size: int = len(nums)
    increasing_lis_dp: list[int] = [1] * size
    decreasing_lis_dp: list[int] = [1] * size
    max_length: int = 1

    # 2. Find the longest increasing subsequence ending at each index.
    for index in range(1, size):
        for pre_index in range(index):
            if (
                nums[index] > nums[pre_index]
                and 1 + increasing_lis_dp[pre_index] > increasing_lis_dp[index]
            ):
                increasing_lis_dp[index] = 1 + increasing_lis_dp[pre_index]

    # 3. Find the longest decreasing subsequence starting at each index.
    for index in range(size - 1, -1, -1):
        for pre_index in range(size - 1, index, -1):
            if (
                nums[index] > nums[pre_index]
                and 1 + decreasing_lis_dp[pre_index] > decreasing_lis_dp[index]
            ):
                decreasing_lis_dp[index] = 1 + decreasing_lis_dp[pre_index]
        # 4. Combine both sides after the inner loop and count the peak once.
        max_length = max(
            max_length, (decreasing_lis_dp[index] + increasing_lis_dp[index] - 1)
        )

    return max_length


def solve() -> None:
    nums = [5, 1, 4, 2, 3, 6, 8, 7]
    expected = 6
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Second original example.
    nums = [10, 20, 30, 40, 50, 40, 30, 20]
    expected = 8
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One value at the minimum bound.
    nums = [-1_000_000]
    expected = 1
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One value at the maximum bound.
    nums = [1_000_000]
    expected = 1
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly increasing with the peak at the end.
    nums = [-3, -1, 0, 2]
    expected = 4
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Strictly decreasing with the peak at the start.
    nums = [8, 5, 2, -1]
    expected = 4
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal values cannot extend either side.
    nums = [4, 4, 4]
    expected = 1
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip a duplicate peak.
    nums = [1, 4, 4, 2]
    expected = 3
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use both value bounds in a single bitonic subsequence.
    nums = [-1_000_000, 0, 1_000_000, -1]
    expected = 4
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip an early large value to get a longer result.
    nums = [20, 1, 3, 5, 4, 2]
    expected = 5
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip a late large value after the falling part.
    nums = [1, 3, 5, 4, 2, 20]
    expected = 5
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A valley can use either monotonic side.
    nums = [5, 1, 4]
    expected = 2
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Use all 1,000 elements in a bitonic input.
    nums = list(range(500)) + list(range(500, 0, -1))
    expected = 1_000
    result = longest_bitonic_subsequence(nums)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
