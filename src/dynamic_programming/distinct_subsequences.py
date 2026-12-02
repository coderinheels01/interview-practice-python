"""Distinct Subsequences

Difficulty: Hard (LeetCode 115 version)

Problem Statement:
    Given a source string text1 and a target string text2, return the
    number of ways to select characters from text1 that form text2 exactly.

    You may delete zero or more source characters, but must preserve the
    relative order of those kept. Selected characters need not be adjacent.
    Each source position can be selected at most once. You cannot insert,
    replace, or rearrange characters.

    Two selections count separately when they use different source indexes,
    even if their selected characters spell the same target string.
    Count the selections that equal text2, rather than counting all possible
    subsequence strings or finding a longest common subsequence.

    Return 0 if the target cannot be formed. Comparisons are case-sensitive.
    Return the exact count; no modulo operation is required in this version.

Constraints (matching LeetCode 115 version):
    1 <= len(text1), len(text2) <= 1000
    Both strings contain English letters (uppercase or lowercase).
    The answer fits in a signed 32-bit integer.

Sample:
    text1 = "rabbbit"
    text2 = "rabbit"
    Output: 3
    The three 'b' characters in text1 are at indexes 2, 3, and 4.
    Select any two of them: [2, 3], [2, 4], or [3, 4]. Keep 'r', 'a',
    'i', and 't' in each selection to obtain three ways to spell "rabbit".

Additional Examples (added for practice):
    1. Several selections with identical characters:
        text1 = "aaa"
        text2 = "aa"
        Output: 3
        Select source index pairs [0, 1], [0, 2], or [1, 2].
        All spell "aa", but the index selections differ.

    2. An exact match:
        text1 = "abc"
        text2 = "abc"
        Output: 1
        Select all three characters. Deleting any would make the result
        too short.

    3. The target is longer than the source:
        text1 = "abc"
        text2 = "abcd"
        Output: 0
        Deleting characters cannot increase the source length.

    4. Matching characters appear in the wrong order:
        text1 = "abc"
        text2 = "ba"
        Output: 0
        The only 'a' occurs before 'b', so selecting "ba" is impossible.

    5. Multiple choices separated by gaps:
        text1 = "babgbag"
        text2 = "bag"
        Output: 5
        The valid source index triples are [0, 1, 3], [0, 1, 6],
        [0, 5, 6], [2, 5, 6], and [4, 5, 6].

    6. Uppercase and lowercase are different:
        text1 = "aAa"
        text2 = "Aa"
        Output: 1
        Only source indexes [1, 2] spell the target with matching case.

Sources:
    https://www.youtube.com/watch?v=nVG7eTiD2bY
    https://leetcode.com/problems/distinct-subsequences/
    The statement, constraints, and sample follow LeetCode 115.
    Additional examples are included for practice.
"""


def distinct_subsequences_recursion(text1: str, text2: str) -> int:
    """Count selections of source positions that spell the target exactly.

    Parameters:
        text1: Nonempty source string of English letters.
        text2: Nonempty target string of English letters.
        The problem allows up to 1000 characters per string and guarantees
        the answer fits a signed 32-bit integer. Comparisons are case-sensitive.

    Returns:
        The number of index selections from text1 forming text2 in order.
        Different source indexes count separately even if their letters
        are identical. Return 0 if impossible; no modulo is applied.
        Neither input is modified and no subsequence strings are built.

    Approach:
        Recursive Include/Exclude (Pick/Not Pick) Enumeration.

        1. Start at the last character of each string. Each recursive call
           counts selections from text1[:index1 + 1] that form the remaining
           target text2[:index2 + 1]. Work backward while preserving order.
        2. Check index2 < 0 first. Every target character has been matched,
           so return 1 for this completed selection. Any unused source
           characters can simply be skipped. This check must come first:
           matching "a" with "a" leads to (-1, -1), which is one success,
           not a failure caused by the source also being exhausted.
        3. If index1 < 0 while target characters remain, return 0. There
           are no source positions left to complete the target.
        4. When characters match, add two recursive counts. Taking the
           source character reduces both indexes because it satisfies the
           current target character. Skipping it reduces only index1, leaving
           that target character to be matched by an earlier source position.
           Both choices are needed: for "abb" and "ab", either source 'b'
           can be selected, giving two distinct selections. Add the counts
           rather than taking their maximum because the task counts ways.
        5. When characters differ, skip only the source character. The
           target must remain unchanged until its current character matches.
           For "axb" and "ab", take the final 'b', skip the unrelated 'x',
           then take 'a'. This produces one successful index selection.
        6. Return the full-string count. For "rabbbit" and "rabbit", choose
           any two of the three source 'b' positions, giving 3 selections.
           A target longer than the available source eventually returns 0
           through the existing base cases; this implementation does not
           add a separate remaining-length check.

    Time Complexity:
        O(2 ** m) is a worst-case upper bound, where m is the source length.
        Each call consumes a source position and may branch into two calls;
        repeated subproblems are recomputed. This is impractical at maximum size.

    Space Complexity:
        O(m) for the recursive stack, excluding the inputs.
        Each call decreases index1. Long sources can exceed Python's default
        recursion depth even when the target is short.
    """
    size1: int = len(text1)
    size2: int = len(text2)

    def count_distinct_subsequence(index1: int, index2: int) -> int:
        # Step 2: Count a fully matched target before checking source exhaustion.
        if index2 < 0:
            return 1
        # Step 3: An exhausted source cannot form a nonempty remaining target.
        if index1 < 0:
            return 0

        # Step 4: Add counts from using this match and skipping this source position.
        if text1[index1] == text2[index2]:
            return count_distinct_subsequence(
                index1=index1 - 1, index2=index2 - 1
            ) + count_distinct_subsequence(index1=index1 - 1, index2=index2)
        else:
            # Step 5: Skip an unrelated source character without moving the target.
            return count_distinct_subsequence(index1=index1 - 1, index2=index2)

    # Steps 1 and 6: Begin at both final characters and return the total count.
    return count_distinct_subsequence(index1=size1 - 1, index2=size2 - 1)


def distinct_subsequences_memoization(text1: str, text2: str) -> int:
    """
    Approach:
        1. Define the state (index1, index2) as the number of ways to form
           text2[:index2 + 1] from text1[:index1 + 1]. Start at the last
           character of each string.
        2. If index2 is negative, return 1 because the target is fully
           matched. Otherwise, if index1 is negative, return 0 because no
           source characters remain. Check these cases before the cache.
        3. Use a two-dimensional cache initialized to -1. Return a cached
           count when available, including a count of 0.
        4. Always count the ways that skip the current source character by
           decreasing index1. When the characters match, also count the
           ways that use the current source character by decreasing both
           indexes. Add these counts because the two choices use different
           source positions.
        5. Store the count for this state before returning it so later
           calls can reuse it.

    Time Complexity:
        O(m * n + m), where m and n are the source and target lengths.
        The table has m rows and m * n cells, and each state is computed
        at most once. For nonempty strings, this simplifies to O(m * n).

    Space Complexity:
        O(m * n + m) for the cache and recursive stack. Each recursive
        step consumes one source character, so long sources can exceed
        Python's recursion limit.
    """
    size1: int = len(text1)
    size2: int = len(text2)
    subsequence_count_dp: list[list[int]] = [[-1] * size2 for _ in range(size1)]

    def count_distinct_subsequence(index1: int, index2: int) -> int:
        if index2 < 0:
            return 1
        if index1 < 0:
            return 0

        if subsequence_count_dp[index1][index2] != -1:
            return subsequence_count_dp[index1][index2]

        if text1[index1] == text2[index2]:
            subsequence_count_dp[index1][index2] = count_distinct_subsequence(
                index1=index1 - 1, index2=index2 - 1
            ) + count_distinct_subsequence(index1=index1 - 1, index2=index2)
            return subsequence_count_dp[index1][index2]
        else:
            subsequence_count_dp[index1][index2] = count_distinct_subsequence(
                index1=index1 - 1, index2=index2
            )
            return subsequence_count_dp[index1][index2]

    return count_distinct_subsequence(index1=size1 - 1, index2=size2 - 1)


def distinct_subsequences_tabulation(text1: str, text2: str) -> int:
    """Count the ways to select source positions that spell the target in order.

    Parameters:
        text1: Source string of English letters.
        text2: Target string of English letters. Matching is case-sensitive.
        The problem allows 1 to 1000 letters in each string and guarantees
        that the answer fits in a signed 32-bit integer.

    Returns:
        The exact number of selections, or 0 if the target is impossible.
        Different selections of source positions count separately. Neither
        input is modified.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Measure both strings. If the target is longer than the source,
           return 0 because each source position can be used only once.
        2. Create a table where cell [index1][index2] counts how many ways
           the first index1 source letters can form the first index2 target
           letters. Initialize each cell to 0. Set column 0 to 1 for every
           row because skipping every source letter gives exactly one way
           to form the empty target. Row 0 stays 0 beyond column 0 because
           an empty source cannot form a nonempty target.
           This is the same base case as `if index2 < 0: return 1` in the
           recursive version. There, index2 is a character position, so
           reaching -1 means all target letters have been matched. Here,
           index2 is a prefix length, so column 0 means zero target letters
           remain to match. For every source prefix, skipping all its
           remaining letters gives exactly one way to finish.
        3. Fill the rest of the table row by row. The indexes are prefix
           lengths, so subtract 1 to find the last letter of each prefix.
           Skipping the current source letter always contributes the count
           from the previous row in the same column. If the letters match,
           using the source letter also contributes the count from the
           previous row and previous column. Add the two counts because
           they represent separate selections.
        4. Return the bottom-right cell, which counts matches for the full
           strings. For "dog" and "do", matching the "o" contributes 1 from
           the cell for "d" and "d". The final "g" is skipped, carrying that
           count forward to the result.

    Time Complexity:
        O(m * n) for nonempty inputs, where m and n are the source and
        target lengths. The code initializes the table and visits m * n
        cells in the nested loops. A longer target returns in O(1) time.

    Space Complexity:
        O(m * n) for nonempty inputs. The table stores (m + 1) * (n + 1)
        counts, and the remaining variables use constant space. The early
        return uses O(1) extra space.
    """
    # Step 1: Compare the lengths before allocating the table.
    size1: int = len(text1)
    size2: int = len(text2)

    if size2 > size1:
        return 0

    # Step 2: Initialize the counts for empty prefixes.
    subsequence_count_dp: list[list[int]] = [
        [0] * (size2 + 1) for _ in range(size1 + 1)
    ]
    for index1 in range(size1 + 1):
        subsequence_count_dp[index1][0] = 1

    # Step 3: Count selections that skip or use the current source letter.
    for index1 in range(1, size1 + 1):
        for index2 in range(1, size2 + 1):
            if text1[index1 - 1] == text2[index2 - 1]:
                subsequence_count_dp[index1][index2] = (
                    subsequence_count_dp[index1 - 1][index2 - 1]
                    + subsequence_count_dp[index1 - 1][index2]
                )
            else:
                subsequence_count_dp[index1][index2] = subsequence_count_dp[index1 - 1][
                    index2
                ]

    # Step 4: Read the count for the full source and target.
    return subsequence_count_dp[size1][size2]


def distinct_subsequences_tabulation_space_optimized(text1: str, text2: str) -> int:
    """Count the ways to select source positions that spell the target in order.

    Parameters:
        text1: Source string of English letters.
        text2: Target string of English letters. Matching is case-sensitive.
        The problem allows 1 to 1000 letters per string and guarantees
        that the answer fits in a signed 32-bit integer.

    Returns:
        The exact count, or 0 if the target cannot be formed. Selections
        using different source positions count separately. Neither input
        is modified.

    Approach:
        Bottom-up dynamic programming with two rolling rows.

        1. Return 0 if the target is longer than the source. Each source
           position can be selected only once.
        2. Start with the row for an empty source. Each column index2
           represents the first index2 target letters. Set column 0 to 1
           because choosing nothing forms the empty target in one way.
           All other columns start at 0.
        3. Build one row for each source prefix of length index1. Set
           column 0 to 1 because skipping all source letters forms the
           empty target. Since both indexes are prefix lengths, subtract
           1 to read the last letter of each prefix.
        4. To skip the current source letter, read the same column in the
           previous row. If the letters match, also add the previous
           row's preceding column because using the letter satisfies one
           target position. For "dog" and "do", the "do" source row gets
           its count of 1 for target "do" from the "d" source row and "d"
           target column by using "o". The "dog" row carries that count
           forward by skipping "g".
        5. After building each row, make it the previous row for the next
           iteration. After the final source row, read column size2 for
           the full target.

    Time Complexity:
        O(m * n) for nonempty inputs of lengths m and n. Each of the m
        source rows initializes n + 1 cells and computes n counts.
        A longer target returns in O(1) time.

    Space Complexity:
        O(n) for the two rows of n + 1 counts each. A longer target
        returns before either row is allocated.
    """
    # Step 1: Check whether the source is long enough.
    size1: int = len(text1)
    size2: int = len(text2)

    if size2 > size1:
        return 0

    # Step 2: Initialize the row for an empty source.
    prev_subsequence_count_dp: list[int] = [0] * (size2 + 1)
    prev_subsequence_count_dp[0] = 1

    for index1 in range(1, size1 + 1):
        # Step 3: Start the current row with one way to form the empty target.
        curr_subsequence_count_dp: list[int] = [0] * (size2 + 1)
        curr_subsequence_count_dp[0] = 1
        # Step 4: Count ways to skip or use the current source letter.
        for index2 in range(1, size2 + 1):
            if text1[index1 - 1] == text2[index2 - 1]:
                curr_subsequence_count_dp[index2] = (
                    prev_subsequence_count_dp[index2 - 1]
                    + prev_subsequence_count_dp[index2]
                )
            else:
                curr_subsequence_count_dp[index2] = prev_subsequence_count_dp[index2]
        # Step 5: Carry the completed row forward.
        prev_subsequence_count_dp = curr_subsequence_count_dp
    return prev_subsequence_count_dp[size2]


def distinct_subsequences_tabulation_space_optimized2(text1: str, text2: str) -> int:
    """Count the ways to select source positions that spell the target in order.

    Parameters:
        text1: Source string of English letters.
        text2: Target string of English letters. Matching is case-sensitive.
        The problem allows 1 to 1000 letters per string and guarantees
        that the answer fits in a signed 32-bit integer.

    Returns:
        The exact count, or 0 if the target cannot be formed. Different
        selections of source positions count separately. Neither input
        is modified.

    Approach:
        Bottom-up dynamic programming with one row updated in place.

        1. Return 0 if the target is longer than the source because each
           source position can be selected only once.
        2. Start with the counts for an empty source. Column index2 holds
           the count for the first index2 target letters. Set column 0
           to 1 because choosing nothing forms the empty target in one way.
           Leave the other columns at 0.
        3. Read source letters from left to right. For each source letter,
           visit target columns from right to left, leaving column 0 at 1.
           Both indexes are prefix lengths, so subtract 1 to read the
           last letter of each prefix. Moving backward keeps the preceding
           column at its old value until the current column has used it.
        4. The existing count in a column covers skipping the current
           source letter. When the letters match, add the preceding
           column's count to include ways that use the source letter.
           For "dog" and "do", processing "o" adds the count for "d" to
           the count for "do". Processing "g" leaves that count at 1.
           To see why update order matters, consider "xy" and "xx".
           Updating left to right would let the first "x" fill column 1
           and then immediately use that new count to fill column 2,
           counting the same source position twice.
        5. Return the count in column size2 after processing the source.

    Time Complexity:
        O(m * n) for nonempty inputs of lengths m and n. The loops visit
        all n target columns for each of the m source letters, plus a
        one-time initialization of n + 1 cells.

    Space Complexity:
        O(n) extra space for the single list of n + 1 counts. The other
        variables use constant space. A longer target returns before
        allocating the list, using O(1) time and extra space.
    """
    # Step 1: Check whether the source is long enough.
    size1: int = len(text1)
    size2: int = len(text2)

    if size2 > size1:
        return 0

    # Step 2: Initialize the counts for an empty source.
    subsequence_count_dp: list[int] = [0] * (size2 + 1)
    subsequence_count_dp[0] = 1

    for index1 in range(1, size1 + 1):
        # Step 3: Move backward so the preceding column still holds its old count.
        for index2 in range(size2, 0, -1):
            # Step 4: Add the ways to use this letter when it matches.
            if text1[index1 - 1] == text2[index2 - 1]:
                subsequence_count_dp[index2] = (
                    subsequence_count_dp[index2 - 1] + subsequence_count_dp[index2]
                )

    # Step 5: Read the count for the full target.
    return subsequence_count_dp[size2]


def solve() -> None:
    # Sample from the question.
    # text1 = "rabbbit"
    # text2 = "rabbit"
    # expected = 3
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single matching character.
    # text1 = "a"
    # text2 = "a"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single different characters.
    # text1 = "a"
    # text2 = "z"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Identical strings.
    # text1 = "abc"
    # text2 = "abc"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Target longer than source.
    # text1 = "abc"
    # text2 = "abcd"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Wrong character order.
    # text1 = "abc"
    # text2 = "ba"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # No shared characters.
    # text1 = "abc"
    # text2 = "xyz"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Repeated source positions count separately.
    # text1 = "aaa"
    # text2 = "aa"
    # expected = 3
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Multiple choices separated by gaps.
    # text1 = "babgbag"
    # text2 = "bag"
    # expected = 5
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Matching case matters.
    # text1 = "aAa"
    # text2 = "Aa"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Different case is not a match.
    # text1 = "abc"
    # text2 = "ABC"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Repeated uppercase characters.
    # text1 = "AAA"
    # text2 = "AA"
    # expected = 3
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Unrelated character in middle.
    # text1 = "axb"
    # text2 = "ab"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Unrelated characters around target.
    # text1 = "xabz"
    # text2 = "ab"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single target with several occurrences.
    # text1 = "banana"
    # text2 = "a"
    # expected = 3
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single target at beginning.
    # text1 = "abc"
    # text2 = "a"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single target in middle.
    # text1 = "abc"
    # text2 = "b"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single target at end.
    # text1 = "abc"
    # text2 = "c"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Source exhausted before target.
    # text1 = "a"
    # text2 = "aa"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Both indexes exhausted after successful match.
    # text1 = "ab"
    # text2 = "ab"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Several choices for each character.
    # text1 = "aabb"
    # text2 = "ab"
    # expected = 4
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Interleaved repeated characters.
    # text1 = "abab"
    # text2 = "ab"
    # expected = 3
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Skipping last match can still succeed.
    # text1 = "abb"
    # text2 = "ab"
    # expected = 2
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # All repeated characters selected.
    # text1 = "aaaa"
    # text2 = "aaaa"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Choose three of six positions.
    # text1 = "aaaaaa"
    # text2 = "aaa"
    # expected = 20
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Target starts with absent character.
    # text1 = "abcabc"
    # text2 = "zab"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Target ends with absent character.
    # text1 = "abcabc"
    # text2 = "abz"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Longer target with repeated characters.
    # text1 = "aaaa"
    # text2 = "aaaaa"
    # expected = 0
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Alphabet endpoints with case distinctions.
    # text1 = "zZz"
    # text2 = "zz"
    # expected = 1
    # result = distinct_subsequences_recursion(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization: count selections that spell the target exactly.
    # text1 = "rabbbit"
    # text2 = "rabbit"
    # expected = 3
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 1: count source index selections forming the target.
    # text1 = "rabbbit"
    # text2 = "rabbit"
    # expected = 3
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 2: count source index selections forming the target.
    # text1 = "a"
    # text2 = "a"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 3: count source index selections forming the target.
    # text1 = "a"
    # text2 = "z"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 4: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "abc"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 5: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "abcd"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 6: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "ba"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 7: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "xyz"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 8: count source index selections forming the target.
    # text1 = "aaa"
    # text2 = "aa"
    # expected = 3
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 9: count source index selections forming the target.
    # text1 = "babgbag"
    # text2 = "bag"
    # expected = 5
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 10: count source index selections forming the target.
    # text1 = "aAa"
    # text2 = "Aa"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 11: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "ABC"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 12: count source index selections forming the target.
    # text1 = "AAA"
    # text2 = "AA"
    # expected = 3
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 13: count source index selections forming the target.
    # text1 = "axb"
    # text2 = "ab"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 14: count source index selections forming the target.
    # text1 = "xabz"
    # text2 = "ab"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 15: count source index selections forming the target.
    # text1 = "banana"
    # text2 = "a"
    # expected = 3
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 16: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "a"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 17: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "b"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 18: count source index selections forming the target.
    # text1 = "abc"
    # text2 = "c"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 19: count source index selections forming the target.
    # text1 = "a"
    # text2 = "aa"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 20: count source index selections forming the target.
    # text1 = "ab"
    # text2 = "ab"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 21: count source index selections forming the target.
    # text1 = "aabb"
    # text2 = "ab"
    # expected = 4
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 22: count source index selections forming the target.
    # text1 = "abab"
    # text2 = "ab"
    # expected = 3
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 23: count source index selections forming the target.
    # text1 = "abb"
    # text2 = "ab"
    # expected = 2
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 24: count source index selections forming the target.
    # text1 = "aaaa"
    # text2 = "aaaa"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 25: count source index selections forming the target.
    # text1 = "aaaaaa"
    # text2 = "aaa"
    # expected = 20
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 26: count source index selections forming the target.
    # text1 = "abcabc"
    # text2 = "zab"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 27: count source index selections forming the target.
    # text1 = "abcabc"
    # text2 = "abz"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 28: count source index selections forming the target.
    # text1 = "aaaa"
    # text2 = "aaaaa"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 29: count source index selections forming the target.
    # text1 = "zZz"
    # text2 = "zz"
    # expected = 1
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 30: count source index selections forming the target.
    # text1 = "a" * 30
    # text2 = "a" * 15
    # expected = 155117520
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 31: count source index selections forming the target.
    # text1 = "a" * 100
    # text2 = "a"
    # expected = 100
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 32: count source index selections forming the target.
    # text1 = "a" * 100
    # text2 = "b"
    # expected = 0
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Memoization case 33: count source index selections forming the target.
    # text1 = "ab" * 30
    # text2 = "ab"
    # expected = 465
    # result = distinct_subsequences_memoization(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Sample from the question.
    # text1 = "rabbbit"
    # text2 = "rabbit"
    # expected = 3
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single matching letter.
    # text1 = "Q"
    # text2 = "Q"
    # expected = 1
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single letters with different case.
    # text1 = "Q"
    # text2 = "q"
    # expected = 0
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Target longer than the source.
    # text1 = "d"
    # text2 = "do"
    # expected = 0
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Matching letters in the wrong order.
    # text1 = "dog"
    # text2 = "od"
    # expected = 0
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Match at the beginning.
    # text1 = "dog"
    # text2 = "d"
    # expected = 1
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Match in the middle.
    # text1 = "dog"
    # text2 = "o"
    # expected = 1
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Match at the end.
    # text1 = "dog"
    # text2 = "g"
    # expected = 1
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Nonadjacent matches with different letters.
    # text1 = "dog"
    # text2 = "dg"
    # expected = 1
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Overlapping choices with repeated letters and gaps.
    # text1 = "babgbag"
    # text2 = "bag"
    # expected = 5
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Case-sensitive match among repeated letters.
    # text1 = "aAa"
    # text2 = "Aa"
    # expected = 1
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum source length with a one-letter target.
    # text1 = "x" * 1000
    # text2 = "x"
    # expected = 1000
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum source and target lengths with an exact match.
    # text1 = "Ab" * 500
    # text2 = "Ab" * 500
    # expected = 1
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum target length with a one-letter source.
    # text1 = "x"
    # text2 = "x" * 1000
    # expected = 0
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Large count from choosing 15 of 34 positions.
    # text1 = "x" * 34
    # text2 = "x" * 15
    # expected = 1_855_967_520
    # result = distinct_subsequences_tabulation(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Count the ways to form the target using different source positions.
    # text1 = "rabbbit"
    # text2 = "rabbit"
    # expected = 3
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single matching letter.
    # text1 = "Z"
    # text2 = "Z"
    # expected = 1
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Single letters with different case.
    # text1 = "Z"
    # text2 = "z"
    # expected = 0
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Match at the beginning of the source.
    # text1 = "dog"
    # text2 = "d"
    # expected = 1
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Match in the middle of the source.
    # text1 = "dog"
    # text2 = "o"
    # expected = 1
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Match at the end of the source.
    # text1 = "dog"
    # text2 = "g"
    # expected = 1
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Match with a skipped letter between target letters.
    # text1 = "dog"
    # text2 = "dg"
    # expected = 1
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Target letters appear in the wrong order.
    # text1 = "dog"
    # text2 = "gd"
    # expected = 0
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # One source position cannot match two target positions.
    # text1 = "ab"
    # text2 = "aa"
    # expected = 0
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Several selections with repeated letters and gaps.
    # text1 = "babgbag"
    # text2 = "bag"
    # expected = 5
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Repeated letters produce a large count.
    # text1 = "x" * 34
    # text2 = "x" * 15
    # expected = 1_855_967_520
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum source length with a one-letter target.
    # text1 = "x" * 1000
    # text2 = "x"
    # expected = 1000
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum target length with a one-letter source.
    # text1 = "x"
    # text2 = "x" * 1000
    # expected = 0
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Exact match at both maximum lengths.
    # text1 = "Ab" * 500
    # text2 = "Ab" * 500
    # expected = 1
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Mismatch at the final letter at both maximum lengths.
    # text1 = "Ab" * 500
    # text2 = "Ab" * 499 + "Ac"
    # expected = 0
    # result = distinct_subsequences_tabulation_space_optimized(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Choose two of the three source positions to form the target.
    # text1 = "aaa"
    # text2 = "aa"
    # expected = 3
    # result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Minimum lengths with a match.
    text1 = "z"
    text2 = "z"
    expected = 1
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Minimum lengths with a case mismatch.
    text1 = "Z"
    text2 = "z"
    expected = 0
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A single source position cannot form two target positions.
    text1 = "x"
    text2 = "xx"
    expected = 0
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal lengths with too few matching source positions.
    text1 = "xy"
    text2 = "xx"
    expected = 0
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at the beginning.
    text1 = "dog"
    text2 = "d"
    expected = 1
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match in the middle.
    text1 = "dog"
    text2 = "o"
    expected = 1
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match at the end.
    text1 = "dog"
    text2 = "g"
    expected = 1
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Match with an intervening letter skipped.
    text1 = "dog"
    text2 = "dg"
    expected = 1
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Target letters appear in the wrong order.
    text1 = "dog"
    text2 = "gd"
    expected = 0
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated letters and gaps allow several selections.
    text1 = "babgbag"
    text2 = "bag"
    expected = 5
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum source length with a single-letter target.
    text1 = "x" * 1000
    text2 = "x"
    expected = 1000
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum target length with a single-letter source.
    text1 = "x"
    text2 = "x" * 1000
    expected = 0
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Exact match at both maximum lengths.
    text1 = "Ab" * 500
    text2 = "Ab" * 500
    expected = 1
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Final letter differs at both maximum lengths.
    text1 = "Ab" * 500
    text2 = "Ab" * 499 + "Ac"
    expected = 0
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose 15 out of 34 matching positions.
    text1 = "x" * 34
    text2 = "x" * 15
    expected = 1_855_967_520
    result = distinct_subsequences_tabulation_space_optimized2(text1, text2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
