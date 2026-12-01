"""Longest Common Subsequence

Difficulty: Medium

Problem Statement:
    Given strings text1 and text2, return the length of the longest sequence
    of characters that appears in both strings in the same relative order.
    Return 0 when they have no characters in common.

    A subsequence is formed by deleting zero or more characters while
    preserving the order of the characters that remain. The characters
    do not need to be adjacent. For example, "ace" is a subsequence of
    "abcde", but "aec" is not because its characters are out of order.

    Find the maximum length, rather than returning the subsequence itself
    or counting how many common subsequences exist. Each character position
    can be used at most once in a selected subsequence.

Constraints (matching LeetCode 1143 version):
    1 <= len(text1), len(text2) <= 1000
    Both strings contain only lowercase English letters.

Sample:
    text1 = "abcde"
    text2 = "ace"
    Output: 3
    "ace" appears in both strings in order and has length 3.
    The skipped characters in text1 do not prevent it being a subsequence.

Additional Examples (added for practice):
    1. Identical strings:
        text1 = "python"
        text2 = "python"
        Output: 6
        Keep every character: the entire string is common to both.

    2. No shared characters:
        text1 = "abc"
        text2 = "xyz"
        Output: 0
        No character appears in both strings.

    3. Repeated characters:
        text1 = "aabbaa"
        text2 = "aba"
        Output: 3
        Choose an 'a', then a later 'b', then a later 'a' from text1.
        These form all of text2, so no longer common subsequence is possible.

    4. Character order matters:
        text1 = "abc"
        text2 = "cba"
        Output: 1
        Any single character is common, but no pair occurs in the same
        order in both strings.

    5. Skipping characters in both strings:
        text1 = "aggtab"
        text2 = "gxtxayb"
        Output: 4
        "gtab" is a longest common subsequence, despite gaps in both strings.


                  LCS("ab", "xa")
                    'b' ≠ 'a'
                   /           \
          Skip 'b'               Skip 'a'
              /                   \
      LCS("a", "xa")         LCS("ab", "x")
         'a' = 'a'              'b' ≠ 'x'
             |                  /         \
       1 + LCS("", "x")   Skip 'b'       Skip 'x'
             |                |              |
         1 + 0 = 1     LCS("a", "x")  LCS("ab", "")
                          'a' ≠ 'x'          |
                         /         \\         0
                   Skip 'a'     Skip 'x'
                       |             |
                 LCS("", "x")  LCS("a", "")
                       |             |
                       0             0

Sources:
    https://www.youtube.com/watch?v=NPZn9jBrX8U
    https://leetcode.com/problems/longest-common-subsequence/
    The statement, constraints, and sample use the matching LeetCode 1143
    version. Additional examples are added for practice.
"""


def longest_common_subsequence_recursion(text1: str, text2: str) -> int:
    """Return the length of the longest subsequence shared by two strings.

    Parameters:
        text1: A nonempty string of lowercase English letters.
        text2: A nonempty string of lowercase English letters.
        The problem allows up to 1000 characters in each string.

    Returns:
        The maximum number of characters that can be selected from both
        strings in the same order. Selected characters need not be adjacent.
        Return 0 if no characters match. Neither input is modified.

    Approach:
        Recursive Longest Common Subsequence Enumeration.

        1. Start at the last character of each string. Each recursive call
           finds the longest common subsequence length for the prefixes
           ending at index1 and index2, including those positions.
        2. If either index is negative, that prefix has no characters left.
           Return 0 because an empty prefix cannot contribute any matches.
        3. If the current characters match, include that character once:
           add 1 and recurse with both indexes reduced by 1. For "abcde"
           and "ace", the final 'e' matches, leaving prefixes "abcd" and
           "ac". Using both positions prevents reusing the same character.
           Matching final characters can extend an optimal answer for the
           two shorter prefixes, so no skip branches are needed here.
        4. If the characters differ, try skipping the current character of
           text1 and, separately, skipping the current character of text2.
           Keep the larger returned length. For "abc" and "bc", skipping
           the unmatched 'a' eventually allows both 'b' and 'c' to match.
           The branches are alternative subsequences, so compare their
           lengths rather than adding them. Trying both preserves order
           while allowing gaps in either string.
        5. Return the recursive answer for the full strings. For "abcde"
           and "ace", the matches form "ace", so return 3. The function
           returns only the length; it does not construct the subsequence.

    Time Complexity:
        O(2 ** (m + n)) is a loose worst-case upper bound, where m and n
        are the string lengths. Mismatches create two recursive calls,
        and repeated prefix pairs are recomputed.

    Space Complexity:
        O(m + n) for the recursive stack, excluding the inputs.
        Every call reduces at least one index. This plain recursion is not
        practical for the largest allowed strings and can exceed Python's
        default recursion depth.
    """

    def count_longest_common_subsequence(index1: int, index2: int) -> int:
        # Step 2: An exhausted prefix contributes no more matches.
        if index1 < 0 or index2 < 0:
            return 0
        # Step 3: Count a matching character and move both indexes backward.
        if text1[index1] == text2[index2]:
            return 1 + count_longest_common_subsequence(
                index1=index1 - 1, index2=index2 - 1
            )
        # Step 4: Try skipping from either string and keep the longer answer.
        return max(
            count_longest_common_subsequence(index1=index1 - 1, index2=index2),
            count_longest_common_subsequence(index1=index1, index2=index2 - 1),
        )

    # Steps 1 and 5: Start at both final characters and return the full answer.
    return count_longest_common_subsequence(
        index1=len(text1) - 1, index2=len(text2) - 1
    )


def longest_common_subsequence_memoization(text1: str, text2: str) -> int:
    """Return the longest common subsequence length using saved prefix answers.

    Parameters:
        text1: A nonempty string of lowercase English letters.
        text2: A nonempty string of lowercase English letters.
        The problem allows up to 1000 characters per string.

    Returns:
        The maximum number of characters shared in the same relative order.
        Characters need not be adjacent. Return 0 when no characters match.
        Neither input string is modified.

    Approach:
        Top-Down Dynamic Programming (Memoization).

        1. Create longest_common_subsequent_dp with size1 rows and size2
           columns. The cell [index1][index2] stores the longest common
           subsequence length for the prefixes ending at those indexes.
           Initialize cells to -1 to mean uncomputed; 0 is a valid answer.
        2. Start recursion at the last character of each string so the
           initial call considers both full strings.
        3. If either index is negative, its prefix is empty. Return 0
           before accessing the table or strings. This also avoids Python's
           negative indexing, which would otherwise read from the end.
        4. If the current cell is not -1, return its saved answer. The same
           two prefixes always have the same best length, so this prevents
           repeating work when different branches reach the same indexes.
        5. If the current characters match, add 1 to the recursive answer
           with both indexes reduced by 1. Save and return that total.
           For "abcde" and "ace", the final 'e' matches, leaving "abcd"
           and "ac". Both positions are consumed, so neither is reused.
           Matching final characters can extend an optimal answer for the
           shorter prefixes; no skip branches are needed in this case.
        6. Otherwise, calculate left by skipping the current character in
           text1, and right by skipping the current character in text2.
           Call recursion for both: it handles empty prefixes and cached
           answers. For "ab" and "ac", skipping either last character
           eventually finds the shared 'a'. Taking the maximum also handles
           cases where only one skip leads to the best subsequence.
        7. Save max(left, right) in the current cell and return it. These
           are alternative subsequences, so compare their lengths instead
           of adding them. Gaps are allowed, but character order is kept.
           The full-string call returns the final length, such as 3 for
           "abcde" and "ace"; no subsequence string is constructed.

    Time Complexity:
        O(m * n), where m and n are the string lengths. Initializing the
        table and computing each prefix-pair state take constant work per
        cell, apart from recursive calls whose answers are saved.

    Space Complexity:
        O(m * n + m + n) for the table and recursive stack, excluding inputs.
        The stack can reach O(m + n) depth. Maximum-length inputs may exceed
        Python's default recursion limit even though answers are memoized.
    """
    # Step 1: Allocate a table of uncomputed prefix-pair lengths.
    size1: int = len(text1)
    size2: int = len(text2)
    longest_common_subsequent_dp: list[list[int]] = [[-1] * size2 for _ in range(size1)]

    def count_longest_common_subsequence(index1: int, index2: int) -> int:
        # Step 3: Handle empty prefixes before any indexing.
        if index1 < 0 or index2 < 0:
            return 0
        # Step 4: Reuse a previously calculated answer for these prefixes.
        if longest_common_subsequent_dp[index1][index2] != -1:
            return longest_common_subsequent_dp[index1][index2]
        # Step 5: Count a match, move both indexes, and save the answer.
        if text1[index1] == text2[index2]:
            longest_common_subsequent_dp[index1][index2] = (
                1
                + count_longest_common_subsequence(index1=index1 - 1, index2=index2 - 1)
            )
            return longest_common_subsequent_dp[index1][index2]

        # Step 6: Try skipping the current character from either string.
        left: int = count_longest_common_subsequence(index1=index1 - 1, index2=index2)
        right: int = count_longest_common_subsequence(index1=index1, index2=index2 - 1)
        # Step 7: Save and return the longer alternative.
        longest_common_subsequent_dp[index1][index2] = max(left, right)

        return longest_common_subsequent_dp[index1][index2]

    # Step 2: Start at both final characters and return the full-string answer.
    return count_longest_common_subsequence(index1=size1 - 1, index2=size2 - 1)


def longest_common_subsequence_tabulation(text1: str, text2: str) -> int:
    """Return the longest common subsequence length using a table.

    Parameters:
        text1: A nonempty string of lowercase English letters.
        text2: A nonempty string of lowercase English letters.
        The problem allows up to 1000 characters per string.

    Returns:
        The maximum number of characters shared in the same relative order.
        Characters need not be adjacent. Return 0 when no characters match.
        Neither input string is modified.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation).

        1. Create longest_common_subsequent_dp with size1 + 1 rows and
           size2 + 1 columns. The cell [index1][index2] stores the longest
           common subsequence length for text1[:index1] and text2[:index2].
           Here indexes represent prefix lengths, rather than character
           positions, so character access uses index1 - 1 and index2 - 1.
        2. Initialize the table to 0. Row 0 and column 0 represent an empty
           prefix: no characters can be shared with an empty string.
           This extra row and column replace the negative-index base case
           used in recursion and need no separate initialization loops.
        3. Process prefix lengths from 1 through each string's full length.
           Earlier rows and earlier columns are ready before the current
           cell needs them, so all recursive dependencies become lookups.
        4. If the final characters of the two prefixes match, store 1 plus
           the diagonal cell [index1 - 1][index2 - 1]. The diagonal describes
           both prefixes without those final characters. For "abcde" and
           "ace", matching 'e' extends the best answer for "abcd" and "ac".
           Each position is used once, so both prefixes become shorter.
        5. If the characters differ, take the maximum of the cell above
           and the cell to the left. Above excludes the final character of
           the text1 prefix; left excludes that of the text2 prefix. These
           are alternative subsequences, so compare rather than add them.
           For prefixes "ab" and "ac", either skip can expose their shared
           'a', giving length 1. Trying both also covers unequal outcomes.
        6. Return [size1][size2], representing both full strings. For
           "abcde" and "ace", return 3 for the subsequence "ace". The
           function stores only lengths, not the selected characters.

    Time Complexity:
        O(m * n), where m and n are the string lengths. Initializing and
        filling the table requires constant work per cell.

    Space Complexity:
        O(m * n) for the table, excluding the input strings.
        Other variables use constant additional space.
    """
    # Step 1: Use prefix lengths, including an empty prefix for each string.
    size1: int = len(text1)
    size2: int = len(text2)
    # Step 2: Zero initialization handles the empty-prefix row and column.
    longest_common_subsequent_dp: list[list[int]] = [
        [0] * (size2 + 1) for _ in range(size1 + 1)
    ]

    # Step 3: Build answers for increasing prefix lengths.
    for index1 in range(1, size1 + 1):
        for index2 in range(1, size2 + 1):
            # Step 4: A match extends the answer for both shorter prefixes.
            if text1[index1 - 1] == text2[index2 - 1]:
                longest_common_subsequent_dp[index1][index2] = (
                    1 + longest_common_subsequent_dp[index1 - 1][index2 - 1]
                )
            else:
                # Step 5: Skip a character from either prefix and keep the best length.
                longest_common_subsequent_dp[index1][index2] = max(
                    longest_common_subsequent_dp[index1 - 1][index2],
                    longest_common_subsequent_dp[index1][index2 - 1],
                )
    # Step 6: Read the answer for the two full strings.
    return longest_common_subsequent_dp[size1][size2]


def longest_common_subsequence_tabulation_space_optimized(
    text1: str, text2: str
) -> int:
    """Return the longest common subsequence length using two rows.

    Parameters:
        text1: A nonempty string of lowercase English letters.
        text2: A nonempty string of lowercase English letters.
        The problem allows up to 1000 characters per string.

    Returns:
        The maximum number of characters shared in the same relative order.
        Selected characters need not be adjacent. Return 0 if none match.
        Neither input string is modified.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation) with Space Optimization.

        1. Create a zero-filled previous row with size2 + 1 entries. Positions
           represent prefix lengths of text2, including its empty prefix.
           Initially, every answer is 0 because the text1 prefix is empty.
           The arrays store LCS lengths, not characters from either string.
        2. For each prefix of text1, create a fresh zero-filled current row.
           The previous row represents text1[:index1 - 1]; the current row
           represents text1[:index1]. Both rows compare these prefixes with
           prefixes of text2. Position 0 stays 0 for its empty prefix.
        3. Visit text2 prefix lengths from left to right. Compare only their
           final characters, text1[index1 - 1] and text2[index2 - 1], while
           each stored answer describes the entire pair of prefixes.
        4. When the characters match, store 1 plus the previous row at
           index2 - 1. This is the diagonal answer without either final
           character, extended by their one new match. Both positions are
           consumed, so the same character position is not reused.
        5. When characters differ, compare the previous row at index2 with
           the current row at index2 - 1. The previous row excludes the
           current character of text1. The current row's left entry excludes
           the current character of text2, keeping the full text1 prefix.
           It is already filled by the preceding inner-loop iteration:
           resetting the row happens once per outer iteration, not per cell.
           For "ab" and "abc" at 'b' versus 'c', previous[3] is 1 for
           "a" versus "abc", while current[2] is 2 for "ab" versus "ab".
           Choose 2. For "ab" and "xa" at 'b' versus 'a', previous[2]
           is 1 and current[1] is 0, so the previous-row answer wins instead.
        6. After the entire inner loop, make the completed current row the
           previous row. Python assignment shares that list rather than
           copying it. Creating a fresh current row on the next iteration
           keeps the two rows separate. Older rows are no longer needed.
        7. Return the previous row at size2 after all text1 characters are
           processed. This entry describes both full strings. For "abcde"
           and "ace", return 3; the subsequence itself is not constructed.

    Time Complexity:
        O(m * n), where m and n are the string lengths. Each text1 prefix
        requires initializing and filling a row with constant work per entry.

    Space Complexity:
        O(n) for the previous and current rows, excluding the input strings.
        Their length depends on text2; at most two rows are needed at once.
    """
    # Step 1: Initialize the empty-text1 row for every text2 prefix.
    size1: int = len(text1)
    size2: int = len(text2)
    prev_longest_common_subsequent_dp: list[list[int]] = [0] * (size2 + 1)

    # Step 2: Build a fresh row for each longer text1 prefix.
    for index1 in range(1, size1 + 1):
        curr_longest_common_subsequent_dp: list[list[int]] = [0] * (size2 + 1)
        # Step 3: Process text2 prefixes left to right.
        for index2 in range(1, size2 + 1):
            # Step 4: A match extends the previous diagonal answer.
            if text1[index1 - 1] == text2[index2 - 1]:
                curr_longest_common_subsequent_dp[index2] = (
                    1 + prev_longest_common_subsequent_dp[index2 - 1]
                )
            else:
                # Step 5: Compare skipping from text1 (above) or text2 (left).
                curr_longest_common_subsequent_dp[index2] = max(
                    prev_longest_common_subsequent_dp[index2],
                    curr_longest_common_subsequent_dp[index2 - 1],
                )
        # Step 6: Keep this completed row for the next outer iteration.
        prev_longest_common_subsequent_dp = curr_longest_common_subsequent_dp
    # Step 7: Read the answer for both full strings.
    return prev_longest_common_subsequent_dp[size2]


def solve() -> None:
    # Sample from the question.
    text1 = "abcde"
    text2 = "ace"
    expected = 3
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single matching character.
    text1 = "a"
    text2 = "a"
    expected = 1
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single different characters.
    text1 = "a"
    text2 = "z"
    expected = 0
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alphabet endpoints both match.
    text1 = "az"
    text2 = "az"
    expected = 2
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Identical strings.
    text1 = "python"
    text2 = "python"
    expected = 6
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No shared characters.
    text1 = "abc"
    text2 = "xyz"
    expected = 0
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters.
    text1 = "aabbaa"
    text2 = "aba"
    expected = 3
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reversed order.
    text1 = "abc"
    text2 = "cba"
    expected = 1
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Gaps in both strings.
    text1 = "aggtab"
    text2 = "gxtxayb"
    expected = 4
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at beginning.
    text1 = "abc"
    text2 = "axy"
    expected = 1
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match in middle.
    text1 = "bac"
    text2 = "xay"
    expected = 1
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at end.
    text1 = "bca"
    text2 = "xya"
    expected = 1
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character versus longer string.
    text1 = "a"
    text2 = "bcade"
    expected = 1
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer string versus single character.
    text1 = "bcade"
    text2 = "a"
    expected = 1
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character absent.
    text1 = "z"
    text2 = "abcde"
    expected = 0
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All identical characters with unequal lengths.
    text1 = "aaaaaa"
    text2 = "aaa"
    expected = 3
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters with no overlap.
    text1 = "aaaa"
    text2 = "bbbb"
    expected = 0
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire second string is a subsequence.
    text1 = "axbxcxd"
    text2 = "abcd"
    expected = 4
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire first string is a subsequence.
    text1 = "abcd"
    text2 = "axbxcxd"
    expected = 4
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skipping from first string is better.
    text1 = "abc"
    text2 = "bc"
    expected = 2
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skipping from second string is better.
    text1 = "bc"
    text2 = "abc"
    expected = 2
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiple optimal subsequences.
    text1 = "abcbdab"
    text2 = "bdcaba"
    expected = 4
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Contiguous common block.
    text1 = "xxabc"
    text2 = "abcyy"
    expected = 3
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating repeated characters.
    text1 = "ababab"
    text2 = "bababa"
    expected = 5
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Character counts do not override order.
    text1 = "aaabbb"
    text2 = "bbbaaa"
    expected = 3
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Moderate matching strings with shallow recursion.
    text1 = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    text2 = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    expected = 100
    result = longest_common_subsequence_recursion(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Memoization: find the longest common subsequence length.
    text1 = "abcde"
    text2 = "ace"
    expected = 3
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single matching character.
    text1 = "a"
    text2 = "a"
    expected = 1
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single different characters.
    text1 = "a"
    text2 = "z"
    expected = 0
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alphabet endpoints.
    text1 = "az"
    text2 = "az"
    expected = 2
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Identical strings.
    text1 = "python"
    text2 = "python"
    expected = 6
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No shared characters.
    text1 = "abc"
    text2 = "xyz"
    expected = 0
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters.
    text1 = "aabbaa"
    text2 = "aba"
    expected = 3
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reversed order.
    text1 = "abc"
    text2 = "cba"
    expected = 1
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Gaps in both strings.
    text1 = "aggtab"
    text2 = "gxtxayb"
    expected = 4
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at beginning.
    text1 = "abc"
    text2 = "axy"
    expected = 1
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match in middle.
    text1 = "bac"
    text2 = "xay"
    expected = 1
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at end.
    text1 = "bca"
    text2 = "xya"
    expected = 1
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character versus longer string.
    text1 = "a"
    text2 = "bcade"
    expected = 1
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer string versus single character.
    text1 = "bcade"
    text2 = "a"
    expected = 1
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character absent.
    text1 = "z"
    text2 = "abcde"
    expected = 0
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unequal repeated-character counts.
    text1 = "aaaaaa"
    text2 = "aaa"
    expected = 3
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters without overlap.
    text1 = "aaaa"
    text2 = "bbbb"
    expected = 0
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire second string is a subsequence.
    text1 = "axbxcxd"
    text2 = "abcd"
    expected = 4
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire first string is a subsequence.
    text1 = "abcd"
    text2 = "axbxcxd"
    expected = 4
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip from first string.
    text1 = "abc"
    text2 = "bc"
    expected = 2
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip from second string.
    text1 = "bc"
    text2 = "abc"
    expected = 2
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiple optimal subsequences.
    text1 = "abcbdab"
    text2 = "bdcaba"
    expected = 4
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Contiguous common block.
    text1 = "xxabc"
    text2 = "abcyy"
    expected = 3
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating repeated characters.
    text1 = "ababab"
    text2 = "bababa"
    expected = 5
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Counts do not override order.
    text1 = "aaabbb"
    text2 = "bbbaaa"
    expected = 3
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Many matching characters.
    text1 = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    text2 = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    expected = 100
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Many repeated mismatch states.
    text1 = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    text2 = "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
    expected = 0
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer first string and shorter second string.
    text1 = "abababababababababababababababababababababababababababababababababababababababab"
    text2 = "abababababababababababababababababababab"
    expected = 40
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Shorter first string and longer second string.
    text1 = "abababababababababababababababababababab"
    text2 = "abababababababababababababababababababababababababababababababababababababababab"
    expected = 40
    result = longest_common_subsequence_memoization(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Tabulation: find the longest common subsequence length.
    text1 = "abcde"
    text2 = "ace"
    expected = 3
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single matching character.
    text1 = "a"
    text2 = "a"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single different characters.
    text1 = "a"
    text2 = "z"
    expected = 0
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Identical strings.
    text1 = "python"
    text2 = "python"
    expected = 6
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No shared characters.
    text1 = "abc"
    text2 = "xyz"
    expected = 0
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters.
    text1 = "aabbaa"
    text2 = "aba"
    expected = 3
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reversed order.
    text1 = "abc"
    text2 = "cba"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Gaps in both strings.
    text1 = "aggtab"
    text2 = "gxtxayb"
    expected = 4
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at beginning.
    text1 = "abc"
    text2 = "axy"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match in middle.
    text1 = "bac"
    text2 = "xay"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at end.
    text1 = "bca"
    text2 = "xya"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character versus longer string.
    text1 = "a"
    text2 = "bcade"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer string versus single character.
    text1 = "bcade"
    text2 = "a"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character absent.
    text1 = "z"
    text2 = "abcde"
    expected = 0
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unequal repeated-character counts.
    text1 = "aaaaaa"
    text2 = "aaa"
    expected = 3
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire second string is a subsequence.
    text1 = "axbxcxd"
    text2 = "abcd"
    expected = 4
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire first string is a subsequence.
    text1 = "abcd"
    text2 = "axbxcxd"
    expected = 4
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip from first string.
    text1 = "abc"
    text2 = "bc"
    expected = 2
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip from second string.
    text1 = "bc"
    text2 = "abc"
    expected = 2
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiple optimal subsequences.
    text1 = "abcbdab"
    text2 = "bdcaba"
    expected = 4
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Contiguous common block.
    text1 = "xxabc"
    text2 = "abcyy"
    expected = 3
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating repeated characters.
    text1 = "ababab"
    text2 = "bababa"
    expected = 5
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Counts do not override order.
    text1 = "aaabbb"
    text2 = "bbbaaa"
    expected = 3
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alphabet endpoints.
    text1 = "az"
    text2 = "za"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with every character matching.
    text1 = "a" * 1000
    text2 = "a" * 1000
    expected = 1000
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with no shared characters.
    text1 = "a" * 1000
    text2 = "z" * 1000
    expected = 0
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum first length and minimum second length.
    text1 = "a" * 999 + "z"
    text2 = "z"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum first length and maximum second length.
    text1 = "z"
    text2 = "a" * 999 + "z"
    expected = 1
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum alternating strings shifted by one.
    text1 = "ab" * 500
    text2 = "ba" * 500
    expected = 999
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with reversed character groups.
    text1 = "a" * 500 + "b" * 500
    text2 = "b" * 500 + "a" * 500
    expected = 500
    result = longest_common_subsequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized tabulation: find the longest common subsequence length.
    text1 = "abcde"
    text2 = "ace"
    expected = 3
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single matching character.
    text1 = 'a'
    text2 = 'a'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single different characters.
    text1 = 'a'
    text2 = 'z'
    expected = 0
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Identical strings.
    text1 = 'python'
    text2 = 'python'
    expected = 6
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No shared characters.
    text1 = 'abc'
    text2 = 'xyz'
    expected = 0
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters.
    text1 = 'aabbaa'
    text2 = 'aba'
    expected = 3
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reversed order.
    text1 = 'abc'
    text2 = 'cba'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Gaps in both strings.
    text1 = 'aggtab'
    text2 = 'gxtxayb'
    expected = 4
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at beginning.
    text1 = 'abc'
    text2 = 'axy'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match in middle.
    text1 = 'bac'
    text2 = 'xay'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at end.
    text1 = 'bca'
    text2 = 'xya'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character versus longer string.
    text1 = 'a'
    text2 = 'bcade'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer string versus single character.
    text1 = 'bcade'
    text2 = 'a'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character absent.
    text1 = 'z'
    text2 = 'abcde'
    expected = 0
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unequal repeated-character counts.
    text1 = 'aaaaaa'
    text2 = 'aaa'
    expected = 3
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire second string is a subsequence.
    text1 = 'axbxcxd'
    text2 = 'abcd'
    expected = 4
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire first string is a subsequence.
    text1 = 'abcd'
    text2 = 'axbxcxd'
    expected = 4
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip from first string.
    text1 = 'abc'
    text2 = 'bc'
    expected = 2
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip from second string.
    text1 = 'bc'
    text2 = 'abc'
    expected = 2
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Previous row beats current left entry.
    text1 = 'ab'
    text2 = 'xa'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Current left entry beats previous row.
    text1 = 'ab'
    text2 = 'abc'
    expected = 2
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Multiple optimal subsequences.
    text1 = 'abcbdab'
    text2 = 'bdcaba'
    expected = 4
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Contiguous common block.
    text1 = 'xxabc'
    text2 = 'abcyy'
    expected = 3
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating repeated characters.
    text1 = 'ababab'
    text2 = 'bababa'
    expected = 5
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Counts do not override order.
    text1 = 'aaabbb'
    text2 = 'bbbaaa'
    expected = 3
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alphabet endpoints.
    text1 = 'az'
    text2 = 'za'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with every character matching.
    text1 = 'a' * 1000
    text2 = 'a' * 1000
    expected = 1000
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with no shared characters.
    text1 = 'a' * 1000
    text2 = 'z' * 1000
    expected = 0
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum first length and minimum second length.
    text1 = 'a' * 999 + 'z'
    text2 = 'z'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum first length and maximum second length.
    text1 = 'z'
    text2 = 'a' * 999 + 'z'
    expected = 1
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum alternating strings shifted by one.
    text1 = 'ab' * 500
    text2 = 'ba' * 500
    expected = 999
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with reversed character groups.
    text1 = 'a' * 500 + 'b' * 500
    text2 = 'b' * 500 + 'a' * 500
    expected = 500
    result = longest_common_subsequence_tabulation_space_optimized(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
