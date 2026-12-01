"""Print Longest Common Subsequence

Problem Statement:
    Given two strings text1 and text2, find one longest common subsequence
    and return it as a string. The caller can print the returned string.

    A subsequence is formed by deleting zero or more characters without
    changing the relative order of the remaining characters. Its characters
    do not need to be adjacent. For example, "ace" is a subsequence of
    "abcde", but "aec" is not.

    The returned string must be a subsequence of both inputs and have the
    greatest possible length. Return the characters themselves, rather
    than just their count. If several longest common subsequences exist,
    return any one of them; no alphabetical tie-breaking is required.
    If the strings have no characters in common, return an empty string.

Input Assumptions:
    text1 and text2 are nonempty strings containing lowercase English letters.
    Repeated characters are allowed, but each character position can be
    used at most once in the selected subsequence.

Sample (added for practice):
    text1 = "abcde"
    text2 = "ace"
    Output: "ace"
    The characters 'a', 'c', and 'e' appear in order in both strings.
    They form a common subsequence of maximum length 3.

Additional Examples (added for practice):
    1. Identical strings:
        text1 = "python"
        text2 = "python"
        Output: "python"
        Every character can be kept in both strings.

    2. No shared characters:
        text1 = "abc"
        text2 = "xyz"
        Output: ""
        There are no matching characters, so the result is empty.

    3. Repeated characters:
        text1 = "aabbaa"
        text2 = "aba"
        Output: "aba"
        Select an 'a', a later 'b', and a later 'a' from text1.
        This keeps all three characters of text2.

    4. Skipping characters in both inputs:
        text1 = "aggtab"
        text2 = "gxtxayb"
        Output: "gtab"
        These four characters occur in order in both strings despite gaps.

    5. Multiple correct answers:
        text1 = "abc"
        text2 = "bac"
        Output: "ac" or "bc"
        Both are common subsequences of maximum length 2. Either is valid;
        returning both or choosing alphabetically is not required.

Sources:
    https://www.youtube.com/watch?v=-zI4mrF2Pb4
    The video covers printing an LCS. This template returns it so solve()
    can check and print it. Examples above are added for practice.
"""


def print_longest_common_subsequence(text1: str, text2: str) -> str:
    """Return one longest common subsequence as a string.

    Parameters:
        text1: A nonempty string of lowercase English letters.
        text2: A nonempty string of lowercase English letters.

    Returns:
        A longest subsequence shared by both strings in the same relative
        order. Characters need not be adjacent. Return an empty string if
        none match. When several longest answers exist, return one of them;
        alphabetical ordering is not guaranteed. Neither input is modified.
        The function returns the string; solve() handles printing it.

    Approach:
        Bottom-Up Dynamic Programming (Tabulation) with LCS Reconstruction.

        1. Allocate longest_common_subsequent_dp with size1 + 1 rows and
           size2 + 1 columns. The cell [index1][index2] stores the LCS length
           for text1[:index1] and text2[:index2]. Row 0 and column 0 remain
           zero because an empty prefix has no characters to match.
        2. Fill cells for increasing prefix lengths. If their final
           characters match, store 1 plus the diagonal answer for both
           shorter prefixes. Otherwise, store the maximum of above and left,
           representing skipping a character from either string. These cells
           store lengths; the actual subsequence is reconstructed afterward.
        3. Create an empty result list and start at [size1][size2], the
           final valid table cell. A table dimension of size1 + 1 has indexes
           0 through size1. The extra row represents an empty prefix, not
           an additional character. Characters are accessed at index1 - 1
           and index2 - 1. Stop when either prefix length becomes zero.
        4. When the current characters match, append that character and
           move diagonally by decreasing both indexes. This follows the
           match that extended the shorter-prefix answer and consumes both
           character positions so neither is reused.
        5. When characters differ, move toward the larger neighboring LCS
           length: upward if above is strictly greater, otherwise left.
           These moves skip a character without losing the best available
           length. A tie moves left in this implementation; either neighbor
           can lead to a valid longest answer, so no alphabetical tie rule
           is required.
        6. Reverse result because backtracking discovers characters from
           the end toward the beginning. For "abcde" and "ace", it collects
           ['e', 'c', 'a']; reversing gives ['a', 'c', 'e'].
        7. Join the characters with an empty separator and return the string,
           giving "ace" in that example. Returning the characters rather
           than the table's final number distinguishes this task from
           calculating only the LCS length.

    Time Complexity:
        O(m * n), where m and n are the string lengths. Filling the table
        dominates the O(m + n) backtracking and the reversal and joining.

    Space Complexity:
        O(m * n) for the table, excluding the inputs. The result list and
        returned string additionally use O(L) space, where L is the LCS length.
    """
    # Step 1: Allocate prefix-length answers, including empty prefixes.
    size1: int = len(text1)
    size2: int = len(text2)
    longest_common_subsequent_dp: list[list[int]] = [
        [0] * (size2 + 1) for _ in range(size1 + 1)
    ]

    # Step 2: Fill LCS lengths from matching diagonals or the better neighbor.
    for index1 in range(1, size1 + 1):
        for index2 in range(1, size2 + 1):
            if text1[index1 - 1] == text2[index2 - 1]:
                longest_common_subsequent_dp[index1][index2] = (
                    1 + longest_common_subsequent_dp[index1 - 1][index2 - 1]
                )
            else:
                longest_common_subsequent_dp[index1][index2] = max(
                    longest_common_subsequent_dp[index1 - 1][index2],
                    longest_common_subsequent_dp[index1][index2 - 1],
                )

    # Step 3: Start reconstruction at the final valid cell, not size + 1.
    result: list[str] = []
    index1 = size1
    index2 = size2
    while index1 > 0 and index2 > 0:
        if text1[index1 - 1] == text2[index2 - 1]:
            # Step 4: Collect a matched character and consume both positions.
            result.append(text1[index1 - 1])
            index1 -= 1
            index2 -= 1
        else:
            # Step 5: Follow the larger answer; ties move left.
            if (
                longest_common_subsequent_dp[index1 - 1][index2]
                > longest_common_subsequent_dp[index1][index2 - 1]
            ):
                index1 -= 1
            else:
                index2 -= 1
    # Step 6: Restore the forward order of characters collected backward.
    result.reverse()
    # Step 7: Join the characters and return one longest common subsequence.
    result_str: str = "".join(result)
    return result_str


def solve() -> None:
    # Sample from the question; this example has a unique longest answer.
    text1 = "abcde"
    text2 = "ace"
    expected = "ace"
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Single matching character.
    text1 = 'a'
    text2 = 'a'
    expected = 'a'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Single different characters.
    text1 = 'a'
    text2 = 'z'
    expected = ''
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Identical strings.
    text1 = 'python'
    text2 = 'python'
    expected = 'python'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # No shared characters.
    text1 = 'abc'
    text2 = 'xyz'
    expected = ''
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Repeated characters.
    text1 = 'aabbaa'
    text2 = 'aba'
    expected = 'aba'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Multiple single-character answers.
    text1 = 'abc'
    text2 = 'cba'
    expected = {'a', 'b', 'c'}
    result = print_longest_common_subsequence(text1, text2)
    assert result in expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Gaps in both strings.
    text1 = 'aggtab'
    text2 = 'gxtxayb'
    expected = 'gtab'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Match at beginning.
    text1 = 'abc'
    text2 = 'axy'
    expected = 'a'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Match in middle.
    text1 = 'bac'
    text2 = 'xay'
    expected = 'a'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Match at end.
    text1 = 'bca'
    text2 = 'xya'
    expected = 'a'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Single character versus longer string.
    text1 = 'a'
    text2 = 'bcade'
    expected = 'a'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Longer string versus single character.
    text1 = 'bcade'
    text2 = 'a'
    expected = 'a'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Single character absent.
    text1 = 'z'
    text2 = 'abcde'
    expected = ''
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Unequal repeated-character counts.
    text1 = 'aaaaaa'
    text2 = 'aaa'
    expected = 'aaa'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Entire second string is a subsequence.
    text1 = 'axbxcxd'
    text2 = 'abcd'
    expected = 'abcd'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Entire first string is a subsequence.
    text1 = 'abcd'
    text2 = 'axbxcxd'
    expected = 'abcd'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Move upward during reconstruction.
    text1 = 'ab'
    text2 = 'xa'
    expected = 'a'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Move left during reconstruction.
    text1 = 'ab'
    text2 = 'abc'
    expected = 'ab'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Multiple longest answers.
    text1 = 'abc'
    text2 = 'bac'
    expected = {'ac', 'bc'}
    result = print_longest_common_subsequence(text1, text2)
    assert result in expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Several tied backtracking choices.
    text1 = 'abcbdab'
    text2 = 'bdcaba'
    expected = {'bcab', 'bcba', 'bdab'}
    result = print_longest_common_subsequence(text1, text2)
    assert result in expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Alternating repeated characters.
    text1 = 'ababab'
    text2 = 'bababa'
    expected = {'ababa', 'babab'}
    result = print_longest_common_subsequence(text1, text2)
    assert result in expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Counts do not override order.
    text1 = 'aaabbb'
    text2 = 'bbbaaa'
    expected = {'aaa', 'bbb'}
    result = print_longest_common_subsequence(text1, text2)
    assert result in expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Alphabet endpoints.
    text1 = 'az'
    text2 = 'za'
    expected = {'a', 'z'}
    result = print_longest_common_subsequence(text1, text2)
    assert result in expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Reconstruction must reverse its collected characters.
    text1 = 'abcdef'
    text2 = 'acef'
    expected = 'acef'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Repeated identical strings.
    text1 = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
    text2 = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
    expected = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")


if __name__ == "__main__":
    solve()
