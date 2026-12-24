"""DP 53. Palindrome Partitioning II

Problem Statement:
    Given a string s, make cuts between adjacent characters so that each
    resulting piece is a palindrome. Return the fewest cuts required.

    A palindrome reads the same forward and backward. Each piece must be
    nonempty and contiguous. Joining the pieces in order must reproduce s.
    If s itself is a palindrome, no cuts are needed.

Constraints (LeetCode 132):
    1 <= len(s) <= 2000
    Each character is a lowercase English letter.

Original Examples:
    1. Input: s = "aab"
       Output: 1
       One cut gives "aa" | "b", both palindromes.

    2. Input: s = "a"
       Output: 0
       A single letter is already a palindrome.

    3. Input: s = "ab"
       Output: 1
       The two letters differ, so they must be separated.

Added Practice Examples:
    1. Input: s = "racecar"
       Output: 0
       The whole word reads the same in both directions.

    2. Input: s = "abc"
       Output: 2
       Only individual letters are palindromes, so both gaps need cuts.

    3. Input: s = "noonabbad"
       Output: 2
       Two cuts give "noon" | "abba" | "d". The only d must stand alone,
       and the remaining prefix "noonabba" needs one more cut.

Sources:
    https://www.youtube.com/watch?v=_H8V5hJUGd0
    https://leetcode.com/problems/palindrome-partitioning-ii/
"""


def minimum_palindrome_cuts_recursion(s: str) -> int:
    """Find the fewest cuts that divide s into nonempty palindromes.

    Args:
        s: A string of 1 to 2,000 lowercase English letters. The function
            reads characters by index and leaves the string unchanged.

    Returns:
        The minimum number of cuts. A single letter or any other string
        that already reads the same in both directions needs zero cuts.

    Approach:
        Backtracking with Two Pointers

        1. Check a candidate piece by comparing its first and last letters.
           If they differ, the piece cannot be a palindrome. Otherwise, move
           both pointers inward until they meet or cross.
        2. Let find_min_partitions count the fewest palindromic pieces needed
           from start_index onward. Once the index reaches the end, there
           are no letters left, so the remaining piece count is zero.
        3. Start with one piece per remaining letter. This always works
           because every single letter is a palindrome.
        4. Try every ending index for the next piece. In "aba", the first
           call checks "a", "ab", and "aba". Keep going after "ab" fails
           because a longer piece can still be a palindrome.
        5. For each palindrome, count one piece and recursively solve the
           rest starting at end_index + 1. When the call returns, keep the
           smallest total and resume the loop. Choosing "a" first gives
           "a" | "b" | "a" (three pieces), while "aba" gives one piece.
        6. Subtract one from the final piece count because cuts go between
           pieces. For example, "aa" | "b" has two pieces and one cut.

    Time Complexity:
        O(2^n) in the worst case for n letters. With identical letters, the
        search explores every way to cut or skip each gap, and most checks
        are short. This is impractical for large inputs.

    Space Complexity:
        O(n) extra space, excluding the input. Taking one letter at a time
        creates up to n nested calls, each storing only indices and counts.
        At 2,000 letters, this can exceed Python's default recursion limit.
    """
    size: int = len(s)

    def is_palindrome(left_index: int, right_index: int) -> bool:
        # 1. Compare the outer letters and move inward.
        while left_index < right_index:
            if s[left_index] != s[right_index]:
                return False

            left_index += 1
            right_index -= 1

        return True

    def find_min_partitions(start_index: int) -> int:
        # 2. An empty remainder needs no pieces.
        if start_index == size:
            return 0
        # 3. Use one piece per remaining letter as the initial upper bound.
        min_partition_count: int = size - start_index
        # 4. Try every endpoint, even after a shorter piece fails.
        for end_index in range(start_index, size):
            if is_palindrome(left_index=start_index, right_index=end_index):
                # 5. Count this palindrome and the best split of the rest.
                current_partition = 1 + find_min_partitions(start_index=end_index + 1)
                min_partition_count = min(min_partition_count, current_partition)

        return min_partition_count

    # 6. Convert the minimum piece count to cuts just once.
    return find_min_partitions(start_index=0) - 1


def minimum_palindrome_cuts_memoization(s: str) -> int:
    """Return the fewest cuts needed to split s into palindromes.

    Args:
        s: A string of 1 to 2,000 lowercase English letters. The function
            leaves s unchanged. Long inputs can exceed Python's recursion
            limit when the search takes one character at a time.

    Returns:
        The minimum number of cuts, or zero if s is already a palindrome.

    Approach:
        Top-Down Dynamic Programming with Memoization and Two Pointers

        1. Create one entry per starting index. Each entry will store the
           fewest palindrome pieces needed from that index to the end.
           None means we have not computed the answer yet.
        2. To check a piece, compare its first and last characters, then
           move both pointers inward. A mismatch rules out the piece.
           If the pointers meet or cross, the piece is a palindrome.
        3. If no characters remain, we need zero pieces. Otherwise, reuse
           the saved answer for this starting index if one exists.
        4. If the entire remaining string is a palindrome, save and return
           one. A nonempty string cannot use fewer pieces.
        5. Start with one piece per remaining character. Try every possible
           end of the first piece. For each palindrome, add one to the
           fewest pieces needed for the rest. Save the smallest total.
        6. Start at index zero and subtract one because cuts separate pieces.
           For example, "aab" splits into "aa" and "b", so two pieces need
           just one cut.

    Time Complexity:
        O(n³) in the worst case, where n is the length of s. Each of n
        starting positions can try up to n endings, and each palindrome
        check can compare up to O(n) character pairs.

    Space Complexity:
        O(n) excluding the input. The partition_count_dp list stores n
        entries, and the recursion stack can hold O(n) calls.
    """
    # 1. Reserve one entry for each starting index.
    size: int = len(s)
    partition_count_dp: list[int | None] = [None] * size

    def is_palindrome(left_index: int, right_index: int) -> bool:
        # 2. Compare the outer characters and move inward.
        while left_index < right_index:
            if s[left_index] != s[right_index]:
                return False
            left_index += 1
            right_index -= 1
        return True

    def find_min_partitions(start_index: int) -> int:
        # 3. Stop at the end or reuse a saved count.
        if start_index == size:
            return 0

        if partition_count_dp[start_index] is not None:
            return partition_count_dp[start_index]

        # 4. One piece is optimal if the whole remainder is a palindrome.
        if is_palindrome(left_index=start_index, right_index=size - 1):
            partition_count_dp[start_index] = 1
            return 1

        # 5. Try each palindrome as the first piece and keep the best total.
        min_count: int = size - start_index

        for end_index in range(start_index, size):
            if is_palindrome(left_index=start_index, right_index=end_index):
                current_count: int = 1 + find_min_partitions(start_index=end_index + 1)
                min_count = min(min_count, current_count)
        partition_count_dp[start_index] = min_count
        return min_count

    # 6. Convert the minimum piece count to cuts.
    return find_min_partitions(start_index=0) - 1


def minimum_palindrome_cuts_tabulation(s: str) -> int:
    """Return the fewest cuts needed to split s into palindromes.

    Args:
        s: A string of 1 to 2,000 lowercase English letters. The function
            leaves the input unchanged.

    Returns:
        The minimum number of cuts. A single character or any longer
        palindrome needs zero cuts.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation) and Two Pointers

        1. Let partition_count_dp[i] store the fewest palindrome pieces
           needed from index i to the end. The extra entry at index size
           stays zero because an empty remainder needs no pieces.
        2. Check a candidate piece by comparing its first and last letters.
           Move both pointers inward after each match. A mismatch rules out
           the piece. If the pointers meet or cross, it is a palindrome.
        3. Visit starting positions from right to left so the answer for
           every shorter remainder is ready. Initially allow one piece per
           remaining character, since every single letter is a palindrome.
        4. Check the entire remaining string first. If it is a palindrome,
           record one piece and move on. No nonempty string needs fewer.
        5. Try each shorter first piece. Python excludes the upper bound of
           range, so stopping at size - 1 skips the ending checked in step 4.
           For each palindrome, count one piece plus the saved minimum for
           the remainder beginning at end_index + 1. Save the smallest total.
        6. Subtract one from the piece count at index zero to get the cuts.
           For example, "aab" splits into "aa" and "b", with one cut between
           the two pieces.

    Time Complexity:
        O(n³) in the worst case, where n is the length of s. Each of n
        starting positions can try up to n endings, and checking a piece
        can take O(n) time.

    Space Complexity:
        O(n) excluding the input. The partition_count_dp list holds n + 1
        counts, and the pointers and counters use constant extra space.
    """
    # 1. Leave the last entry at zero for the empty remainder.
    size: int = len(s)
    partition_count_dp: list[int] = [0] * (size + 1)

    def is_palindrome(left_index: int, right_index: int) -> bool:
        # 2. Compare the outer characters and move inward.
        while left_index < right_index:
            if s[left_index] != s[right_index]:
                return False
            left_index += 1
            right_index -= 1

        return True

    # 3. Work backward so the answer for each remainder is ready.
    for start_index in range(size - 1, -1, -1):
        min_count: int = size - start_index
        # 4. One piece is optimal if the whole remainder is a palindrome.
        if is_palindrome(left_index=start_index, right_index=size - 1):
            partition_count_dp[start_index] = 1
            continue
        # 5. Try shorter first pieces and reuse the counts to their right.
        for end_index in range(start_index, size - 1):
            if is_palindrome(left_index=start_index, right_index=end_index):
                current_count: int = 1 + partition_count_dp[end_index + 1]
                min_count = min(min_count, current_count)
        partition_count_dp[start_index] = min_count

    # 6. Count the cuts between pieces.
    return partition_count_dp[0] - 1


def solve() -> None:
    s = "aab"
    expected = 1
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "a"
    expected = 0
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 0, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aa"
    expected = 0
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 0, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "ab"
    expected = 1
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 1, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aba"
    expected = 0
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 0, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abba"
    expected = 0
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 0, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abca"
    expected = 3
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 3, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "racecar"
    expected = 0
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 0, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abac"
    expected = 1
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 1, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "caba"
    expected = 1
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 1, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "zabbay"
    expected = 2
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 2, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "noonabbad"
    expected = 2
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 2, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abab"
    expected = 1
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 1, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aabbcc"
    expected = 2
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 2, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aabaaab"
    expected = 1
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 1, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "ababbbabbababa"
    expected = 3
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 3, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "z" * 12
    expected = 0
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 0, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abcdefghijklmnopqrstuvwxyz" * 10
    expected = 259
    result = minimum_palindrome_cuts_recursion(s)
    assert result == expected, f"Expected 259, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aab"
    expected = 1
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "a"
    expected = 0
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "zz"
    expected = 0
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "ab"
    expected = 1
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abc"
    expected = 2
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "racecar"
    expected = 0
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abba"
    expected = 0
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abb"
    expected = 1
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abaq"
    expected = 1
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "zabbay"
    expected = 2
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "noonabbad"
    expected = 2
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abab"
    expected = 1
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aabaaab"
    expected = 1
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "ababbbabbababa"
    expected = 3
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "z" * 400
    expected = 0
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abc" * 150
    expected = 449
    result = minimum_palindrome_cuts_memoization(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "noonabbad"
    expected = 2
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "a"
    expected = 0
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "zz"
    expected = 0
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "ab"
    expected = 1
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abc"
    expected = 2
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abba"
    expected = 0
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "racecar"
    expected = 0
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "z" * 32
    expected = 0
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aab"
    expected = 1
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abb"
    expected = 1
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "zabbay"
    expected = 2
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "xabay"
    expected = 2
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aabbcc"
    expected = 2
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abab"
    expected = 1
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "aabaaab"
    expected = 1
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "ababbbabbababa"
    expected = 3
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    s = "abcd" * 500
    expected = 1999
    result = minimum_palindrome_cuts_tabulation(s)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
