"""Minimum Insertions and Deletions to Convert String A to String B

Problem Statement:
    Given strings text1 and text2, return the minimum total number of
    insertions and deletions needed to transform text1 into text2 exactly.

    In one operation, either insert one character anywhere in text1 or
    delete one character from it. Operations at the beginning, middle, and
    end are allowed. Each insertion or deletion costs one operation.

    Replacing a character is not a single allowed operation: delete the old
    character and insert the new one, costing two operations. You cannot
    rearrange existing characters for free. The target text2 stays fixed.

    Return the minimum combined operation count, rather than the sequence
    of edits or separate insertion and deletion counts.

Constraints (matching takeUforward practice version):
    1 <= len(text1), len(text2) <= 1000
    Examples use lowercase English letters.

Sample:
    text1 = "kitten"
    text2 = "sitting"
    Output: 5
    Delete 'k': "kitten" -> "itten".
    Insert 's' at the start: "itten" -> "sitten".
    Delete 'e': "sitten" -> "sittn".
    Insert 'i' before the final 'n': "sittn" -> "sittin".
    Append 'g': "sittin" -> "sitting".
    These five operations achieve the minimum.

Additional Examples (added for practice):
    1. Identical strings:
        text1 = "python"
        text2 = "python"
        Output: 0
        The source already equals the target.

    2. Only deletions are needed:
        text1 = "abcde"
        text2 = "ace"
        Output: 2
        Delete 'b' and 'd', keeping the remaining characters in order.

    3. Only insertions are needed:
        text1 = "ace"
        text2 = "abcde"
        Output: 2
        Insert 'b' between 'a' and 'c', and 'd' between 'c' and 'e'.

    4. Both operation types are needed:
        text1 = "heap"
        text2 = "pea"
        Output: 3
        Delete 'h' to get "eap", delete the final 'p' to get "ea",
        then insert 'p' at the beginning to get "pea".

    5. No shared characters:
        text1 = "abc"
        text2 = "xyz"
        Output: 6
        Delete all three original characters and insert all three target
        characters. None of the original characters can be kept.

    6. A replacement requires two operations:
        text1 = "a"
        text2 = "z"
        Output: 2
        Delete 'a' and insert 'z'.

Sources:
    https://www.youtube.com/watch?v=yMnH0jrir0Q
    https://takeuforward.org/practice/dsa/minimum-insertions-or-deletions-to-convert-string-a-to-b
    The statement, length constraints, and sample follow the matching
    practice problem. Additional examples are included for practice.
"""


def minimum_insertions_deletions_to_convert_string_tabulation(
    text1: str, text2: str
) -> int:
    """Return the fewest insertions and deletions to convert text1 into text2.

    Parameters:
        text1: The nonempty source string to transform.
        text2: The nonempty target string, which stays fixed.
        Each string has at most 1000 characters. Character comparisons
        are case-sensitive.

    Returns:
        The minimum combined insertion and deletion count. Each operation
        affects one character and costs 1; a replacement requires a deletion
        and an insertion. Return 0 for identical strings. Neither input is
        modified, and the actual edits are not constructed.

    Approach:
        Longest Common Subsequence (LCS) via Bottom-Up Dynamic Programming.

        1. Record both lengths and allocate lcs_len_dp with size1 + 1 rows
           and size2 + 1 columns. Cell [index1][index2] stores the LCS length
           of text1[:index1] and text2[:index2]. A common subsequence identifies
           characters that can remain unchanged and in their original order.
        2. Initialize every cell to 0. Row 0 and column 0 represent an empty
           prefix, which shares no characters with any other prefix.
        3. Visit prefix lengths from 1 through the full length of each
           string. Character positions are one less than prefix lengths.
           Earlier rows and columns are ready before the current cell.
        4. If the final characters match, store 1 plus the diagonal cell.
           This keeps the matching character and extends the answer for
           the two prefixes without their final characters.
        5. Otherwise, take the maximum of the cell above and the cell to
           the left. These choices skip a source or target character while
           finding the shared subsequence. Compare their lengths rather
           than adding them because they are alternative selections.
        6. Read the final LCS length L and return size1 + size2 - 2 * L.
           Keep those L shared characters, delete size1 - L source characters,
           and insert size2 - L target characters. Keeping the longest shared
           subsequence minimizes both counts together. Any unchanged source
           characters must appear in target order, so no edit sequence can
           keep more than L of them.
           For "heap" and "pea", the LCS "ea" has length 2: delete 'h' and
           the final 'p', then insert 'p' at the beginning. The total is
           (4 - 2) + (3 - 2) = 3. If no characters are shared, delete the
           entire source and insert the entire target.

    Time Complexity:
        O(m * n), where m and n are the source and target lengths.
        Initializing and filling the table takes constant work per cell.

    Space Complexity:
        O(m * n) for lcs_len_dp, excluding the inputs.
        The remaining variables use constant additional space.
    """
    # Step 1: Measure the strings and use prefix lengths as table indexes.
    size1: int = len(text1)
    size2: int = len(text2)
    # Step 2: Zero initialization handles the empty-prefix row and column.
    lcs_len_dp: list[list[int]] = [[0] * (size2 + 1) for _ in range(size1 + 1)]

    # Step 3: Build LCS lengths for increasing prefix sizes.
    for index1 in range(1, size1 + 1):
        for index2 in range(1, size2 + 1):
            # Step 4: Keep a matching character by extending the diagonal answer.
            if text1[index1 - 1] == text2[index2 - 1]:
                lcs_len_dp[index1][index2] = 1 + lcs_len_dp[index1 - 1][index2 - 1]
            else:
                # Step 5: Skip from either prefix and keep the longer subsequence.
                lcs_len_dp[index1][index2] = max(
                    lcs_len_dp[index1 - 1][index2], lcs_len_dp[index1][index2 - 1]
                )

    # Step 6: Delete source characters outside the LCS and insert target extras.
    return (size1 + size2) - (2 * lcs_len_dp[size1][size2])


def minimum_insertions_deletions_to_convert_string_tabulation_space_optimized(
    text1: str, text2: str
) -> int:
    pass


def solve() -> None:
    # Sample from the question.
    text1 = "kitten"
    text2 = "sitting"
    expected = 5
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single identical characters.
    text1 = 'a'
    text2 = 'a'
    expected = 0
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single replacement costs two operations.
    text1 = 'a'
    text2 = 'z'
    expected = 2
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Identical strings.
    text1 = 'python'
    text2 = 'python'
    expected = 0
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Only deletions.
    text1 = 'abcde'
    text2 = 'ace'
    expected = 2
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Only insertions.
    text1 = 'ace'
    text2 = 'abcde'
    expected = 2
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Both insertions and deletions.
    text1 = 'heap'
    text2 = 'pea'
    expected = 3
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # No shared characters.
    text1 = 'abc'
    text2 = 'xyz'
    expected = 6
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Source longer with repeated characters.
    text1 = 'aaaaaa'
    text2 = 'aaa'
    expected = 3
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Target longer with repeated characters.
    text1 = 'aaa'
    text2 = 'aaaaaa'
    expected = 3
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Delete at beginning.
    text1 = 'xabc'
    text2 = 'abc'
    expected = 1
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Delete in middle.
    text1 = 'abxc'
    text2 = 'abc'
    expected = 1
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Delete at end.
    text1 = 'abcx'
    text2 = 'abc'
    expected = 1
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert at beginning.
    text1 = 'abc'
    text2 = 'xabc'
    expected = 1
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert in middle.
    text1 = 'abc'
    text2 = 'abxc'
    expected = 1
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert at end.
    text1 = 'abc'
    text2 = 'abcx'
    expected = 1
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reversed order cannot be rearranged for free.
    text1 = 'abc'
    text2 = 'cba'
    expected = 4
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several longest common subsequences.
    text1 = 'abcbdab'
    text2 = 'bdcaba'
    expected = 5
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating repeated characters.
    text1 = 'ababab'
    text2 = 'bababa'
    expected = 2
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single source character appears in target.
    text1 = 'a'
    text2 = 'bcade'
    expected = 4
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single target character appears in source.
    text1 = 'bcade'
    text2 = 'a'
    expected = 4
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single source character absent from target.
    text1 = 'z'
    text2 = 'abcde'
    expected = 6
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single target character absent from source.
    text1 = 'abcde'
    text2 = 'z'
    expected = 6
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Different repeated groups preserve order.
    text1 = 'aaabbb'
    text2 = 'bbbaaa'
    expected = 6
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths identical.
    text1 = 'a' * 1000
    text2 = 'a' * 1000
    expected = 0
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths entirely different.
    text1 = 'a' * 1000
    text2 = 'z' * 1000
    expected = 2000
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum source and minimum target.
    text1 = 'a' * 1000
    text2 = 'a'
    expected = 999
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum source and maximum target.
    text1 = 'a'
    text2 = 'a' * 1000
    expected = 999
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum source with absent target character.
    text1 = 'a' * 1000
    text2 = 'z'
    expected = 1001
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum lengths with one changed character.
    text1 = 'a' * 999 + 'b'
    text2 = 'a' * 999 + 'c'
    expected = 2
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum alternating strings shifted by one.
    text1 = 'ab' * 500
    text2 = 'ba' * 500
    expected = 2
    result = minimum_insertions_deletions_to_convert_string_tabulation(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
