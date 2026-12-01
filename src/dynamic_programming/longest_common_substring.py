"""Longest Common Substring

Problem Statement:
    Given two strings text1 and text2, return the length of their longest
    common substring. Return 0 when they share no characters.

    A substring is a consecutive block of characters within a string.
    The selected block must appear without gaps in both strings. For
    example, "bcd" is a substring of "abcde", but "ace" is not.

    Return the maximum length, rather than the substring itself or the
    number of matching blocks. A matching block may appear anywhere in
    either string; it does not have to reach the beginning or end.

Constraints (matching takeUforward practice version):
    1 <= len(text1), len(text2) <= 1000
    Both strings contain only lowercase English letters.

Sample:
    text1 = "abcde"
    text2 = "abfce"
    Output: 2
    "ab" appears consecutively in both strings and has length 2.
    There is no longer block shared by both strings.

Additional Examples (added for practice):
    1. The common block appears at different positions:
        text1 = "abcdxyz"
        text2 = "xyzabcd"
        Output: 4
        "abcd" is shared and is longer than the other shared block "xyz".

    2. Identical strings:
        text1 = "python"
        text2 = "python"
        Output: 6
        The entire string is a common substring.

    3. No shared characters:
        text1 = "abc"
        text2 = "xyz"
        Output: 0
        Even a one-character common substring is impossible.

    4. Gaps cannot be skipped:
        text1 = "abcde"
        text2 = "ace"
        Output: 1
        Each of "a", "c", and "e" is shared, but they do not form a
        consecutive block in text1. "ace" is only a subsequence there.

    5. Repeated characters:
        text1 = "baaaac"
        text2 = "daaab"
        Output: 3
        "aaa" occurs consecutively in both strings. The second string
        does not contain four consecutive copies of 'a'.

Sources:
    https://www.youtube.com/watch?v=_wP9mWNPL5w
    https://takeuforward.org/practice/dsa/longest-common-substring
    The statement, constraints, and sample follow the matching practice
    problem. Additional examples are included for practice.
"""


def longest_common_substring(text1: str, text2: str) -> int:
    """Return the length of the longest consecutive block shared by two strings.

    Parameters:
        text1: A nonempty string of lowercase English letters.
        text2: A nonempty string of lowercase English letters.
        The problem allows up to 1000 characters per string.

    Returns:
        The maximum length of a substring occurring in both strings.
        Characters must be adjacent and in the same order in both inputs.
        Return 0 if no characters match. Neither input is modified.
        The function returns a length, not the substring itself.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation).

        1. Create lcs_substr_len_dp with size1 + 1 rows and size2 + 1 columns.
           The cell [index1][index2] stores the length of the common matching
           run ending exactly at text1[index1 - 1] and text2[index2 - 1].
           It is not the best match anywhere in those prefixes. Initialize
           all cells to 0; row 0 and column 0 represent empty prefixes.
        2. Start max_length at 0 and visit prefix lengths in increasing
           order. Each cell compares one character from each string, and
           its diagonal predecessor has already been computed.
        3. When characters match, store 1 plus the diagonal predecessor.
           This extends the run ending at the immediately preceding pair
           of positions. For "abc" in both strings, the diagonal run grows
           from 1 at 'a' to 2 at 'b' and 3 at 'c'. Moving both positions
           together keeps the matched characters consecutive.
        4. Update max_length whenever a matching run is computed. The best
           substring may end anywhere, so the final table cell alone is
           insufficient. For "abcdx" and "abcdy", the answer is 4 even
           though the final characters differ and the final cell is 0.
        5. On a mismatch, leave the current cell at its initial 0. Each cell
           is visited only once, so no explicit else assignment is needed.
           A mismatch breaks the consecutive run: do not copy the maximum
           from above or left as in the subsequence problem. For "abcxdef"
           and "abcydef", matching runs "abc" and "def" each have length
           3; they cannot be joined across the mismatch into length 6.
        6. Return max_length after checking every character pair. For
           "abcde" and "abfce", the longest shared block is "ab", so return
           2. If no pair matches, max_length remains 0.

    Time Complexity:
        O(m * n), where m and n are the string lengths. Initializing and
        visiting the table takes constant work per cell.

    Space Complexity:
        O(m * n) for lcs_substr_len_dp, excluding the inputs.
        The other variables use constant additional space.
    """
    # Step 1: Allocate zero-filled lengths for runs ending at each pair.
    size1: int = len(text1)
    size2: int = len(text2)
    lcs_substr_len_dp: list[list[int]] = [[0] * (size2 + 1) for _ in range(size1 + 1)]
    # Step 2: Track the best run while visiting increasing prefix lengths.
    max_length: int = 0

    for index1 in range(1, size1 + 1):
        for index2 in range(1, size2 + 1):
            # Step 3: Matching characters extend the immediately preceding run.
            if text1[index1 - 1] == text2[index2 - 1]:
                lcs_substr_len_dp[index1][index2] = (
                    1 + lcs_substr_len_dp[index1 - 1][index2 - 1]
                )

                # Step 4: The longest run can end at any pair of positions.
                max_length = max(max_length, lcs_substr_len_dp[index1][index2])
            # Step 5: A mismatching cell stays 0, breaking the consecutive run.

    # Step 6: Return the greatest run found anywhere in the table.
    return max_length


def solve() -> None:
    # Sample from the question.
    text1 = "abcde"
    text2 = "abfce"
    expected = 2
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single matching character.
    text1 = 'a'
    text2 = 'a'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single different characters.
    text1 = 'a'
    text2 = 'z'
    expected = 0
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Identical strings.
    text1 = 'python'
    text2 = 'python'
    expected = 6
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No shared characters.
    text1 = 'abc'
    text2 = 'xyz'
    expected = 0
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Gaps cannot be skipped.
    text1 = 'abcde'
    text2 = 'ace'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters.
    text1 = 'baaaac'
    text2 = 'daaab'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Common block at different positions.
    text1 = 'abcdxyz'
    text2 = 'xyzabcd'
    expected = 4
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Common prefix.
    text1 = 'abcxx'
    text2 = 'abcyy'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Common suffix.
    text1 = 'xxabc'
    text2 = 'yyabc'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Common block in both middles.
    text1 = 'xabcq'
    text2 = 'yabcr'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire shorter string inside first string.
    text1 = 'xxabczz'
    text2 = 'abc'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Entire shorter string inside second string.
    text1 = 'abc'
    text2 = 'xxabczz'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character versus longer string.
    text1 = 'a'
    text2 = 'bcade'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer string versus single character.
    text1 = 'bcade'
    text2 = 'a'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character absent.
    text1 = 'z'
    text2 = 'abcde'
    expected = 0
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Mismatch breaks a matching run.
    text1 = 'abcxdef'
    text2 = 'abcydef'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longest run occurs before the final cell.
    text1 = 'abcdx'
    text2 = 'abcdy'
    expected = 4
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several blocks tie for maximum.
    text1 = 'abxxcd'
    text2 = 'abyycd'
    expected = 2
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reversed character order.
    text1 = 'abc'
    text2 = 'cba'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating repeated characters.
    text1 = 'ababab'
    text2 = 'bababa'
    expected = 5
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Different repeated-character counts.
    text1 = 'aaaaaa'
    text2 = 'aaa'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alphabet endpoints.
    text1 = 'az'
    text2 = 'za'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Separated runs cannot be combined.
    text1 = 'aaaxaaa'
    text2 = 'aaayaaa'
    expected = 3
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with every character matching.
    text1 = 'a' * 1000
    text2 = 'a' * 1000
    expected = 1000
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with no shared characters.
    text1 = 'a' * 1000
    text2 = 'z' * 1000
    expected = 0
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum first length and minimum second length.
    text1 = 'a' * 999 + 'z'
    text2 = 'z'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum first length and maximum second length.
    text1 = 'z'
    text2 = 'a' * 999 + 'z'
    expected = 1
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum alternating strings shifted by one.
    text1 = 'ab' * 500
    text2 = 'ba' * 500
    expected = 999
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with an interruption.
    text1 = 'a' * 499 + 'x' + 'b' * 500
    text2 = 'a' * 499 + 'y' + 'b' * 500
    expected = 500
    result = longest_common_substring(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
