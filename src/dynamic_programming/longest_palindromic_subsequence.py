"""Longest Palindromic Subsequence

Difficulty: Medium

Problem Statement:
    Given a string text, return the length of its longest palindromic
    subsequence. A palindrome reads the same forward and backward, such
    as "aba", "abba", or a single character.

    Form a subsequence by deleting zero or more characters while preserving
    the order of those that remain. Selected characters need not be adjacent.
    For example, "bbbb" can be selected from "bbbab" by deleting the 'a'.
    You cannot rearrange characters or reuse the same character position.

    Return the maximum length, rather than the palindrome itself or the
    number of palindromic subsequences. Multiple optimal selections may
    exist; only their maximum length matters.

Constraints (matching LeetCode 516 version):
    1 <= len(text) <= 1000
    text contains only lowercase English letters.

Sample:
    text = "bbbab"
    Output: 4
    Delete the 'a' to select "bbbb", a palindrome of length 4.
    The entire string is not a palindrome, so length 5 is impossible.

Additional Examples (added for practice):
    1. An even-length palindrome within the string:
        text = "cbbd"
        Output: 2
        Select "bb". No longer palindromic subsequence exists.

    2. The entire string is already a palindrome:
        text = "racecar"
        Output: 7
        Keep every character; "racecar" reads the same in both directions.

    3. Matching characters separated by gaps:
        text = "agbdba"
        Output: 5
        Delete 'g' to obtain "abdba", a palindrome of length 5.
        The chosen characters do not have to be consecutive.

    4. All characters are different:
        text = "abcde"
        Output: 1
        Any single character is a palindrome. No pair of equal characters
        exists to form the ends of a longer one.

    5. A single character:
        text = "z"
        Output: 1
        The only character is itself a palindrome.

Sources:
    https://www.youtube.com/watch?v=6i_T5kkfv4A
    https://leetcode.com/problems/longest-palindromic-subsequence/
    The statement, constraints, and sample follow the matching LeetCode 516
    version. Additional examples are included for practice.
"""


def longest_palindromic_subsequence_tabulation(text: str) -> int:
    """Return the longest palindromic subsequence length using LCS tabulation.

    Parameters:
        text: A nonempty string of lowercase English letters, at most
            1000 characters long.

    Returns:
        The maximum length of a subsequence that reads the same forward
        and backward. Gaps are allowed, but character order is preserved.
        The input is not modified and the palindrome is not constructed.

    Approach:
        Longest Common Subsequence (LCS) via Bottom-Up Dynamic Programming.

        1. Allocate lcs_palindrome_len_dp with size + 1 rows and columns.
           Cell [index1][index2] stores the LCS length of the corresponding
           prefixes of text and its reverse. The zero row and column
           represent empty prefixes and remain 0.
        2. Reverse text using text[::-1]. The LCS length of a string and
           its reverse equals its longest palindromic subsequence length.
           A palindrome has the same character order when reversed, so it
           can occur as a subsequence in both. This equality concerns the
           optimal length: an arbitrarily reconstructed LCS need not itself
           be a palindrome, but this function returns only the length.
        3. Visit prefix lengths from 1 through size for both strings.
           Prefix length index1 ends at character index1 - 1, and likewise
           for index2. Earlier rows and columns are ready when needed.
        4. If those characters match, store 1 plus the previous diagonal
           cell. This extends the best subsequence of both shorter prefixes
           while consuming one position from each string.
        5. Otherwise, store the maximum of the cell above and the cell to
           the left. These choices skip the current character from one
           string or the other, allowing gaps while preserving order.
           Compare the alternatives instead of adding them.
        6. Return the final cell, which compares both complete strings.
           For "bbbab", the reverse is "babbb" and their LCS length is 4.
           The original string contains the palindromic subsequence "bbbb"
           after deleting 'a'. For "agbdba", deleting 'g' gives "abdba",
           so the result is 5 even though those characters are not adjacent.

    Time Complexity:
        O(n ** 2), where n is len(text). Initializing and filling the square
        table takes constant work per cell; reversing takes O(n) time.

    Space Complexity:
        O(n ** 2) for the table, plus O(n) for reversed_text, excluding the
        input. Other variables use constant additional space.
    """
    # Step 1: Allocate LCS prefix lengths, including empty prefixes.
    size: int = len(text)
    lcs_palindrome_len_dp: list[list[int]] = [[0] * (size + 1) for _ in range(size + 1)]
    # Step 2: Reduce the palindrome-length problem to LCS with the reverse.
    reversed_text: str = text[::-1]

    # Step 3: Build answers for increasing prefix lengths.
    for index1 in range(1, size + 1):
        for index2 in range(1, size + 1):
            # Step 4: Matching characters extend the previous diagonal answer.
            if text[index1 - 1] == reversed_text[index2 - 1]:
                lcs_palindrome_len_dp[index1][index2] = (
                    1 + lcs_palindrome_len_dp[index1 - 1][index2 - 1]
                )
            else:
                # Step 5: Skip from either string and keep the longer subsequence.
                lcs_palindrome_len_dp[index1][index2] = max(
                    lcs_palindrome_len_dp[index1 - 1][index2],
                    lcs_palindrome_len_dp[index1][index2 - 1],
                )

    # Step 6: Read the optimal length for the full string and its reverse.
    return lcs_palindrome_len_dp[size][size]


def longest_palindromic_subsequence_tabulation_space_optimized(text: str) -> int:
    """Return the longest palindromic subsequence length using two LCS rows.

    Parameters:
        text: A nonempty string of lowercase English letters, at most
            1000 characters long.

    Returns:
        The greatest length of a subsequence that reads the same forward
        and backward. Gaps are allowed, but character order is preserved.
        The input is not modified and the palindrome is not constructed.

    Approach:
        Longest Common Subsequence (LCS) via Bottom-Up Dynamic Programming
        with Space Optimization.

        1. Allocate prev_lcs_palindrome_len_dp with size + 1 zero entries.
           Positions represent prefix lengths of reversed_text. Initially,
           the original text prefix is empty, so every LCS length is 0.
           Only the previous and current rows are needed, not the full table.
        2. Reverse text with text[::-1]. The LCS length of a string and its
           reverse equals its longest palindromic subsequence length. A
           palindrome reads the same in reverse and can be selected from
           both. This equality concerns lengths; an arbitrary reconstructed
           LCS need not itself be a palindrome. This function returns only
           the length.
        3. For each prefix of text, allocate a fresh zero-filled current
           row and visit reversed_text prefixes from left to right. The
           previous row represents text[:index1 - 1]; the current row
           represents text[:index1]. Their array positions use index2,
           because columns represent reversed_text prefix lengths.
        4. If the final characters match, store 1 plus the previous row at
           index2 - 1. That diagonal answer excludes both final characters;
           the match extends it once. Character accesses subtract 1 because
           the loops use prefix lengths, not character positions.
        5. Otherwise, store the maximum of the current row at index2 - 1
           and the previous row at index2. The left answer skips a character
           from reversed_text; the above answer skips one from text. The
           left entry has already been filled in this inner loop. Use the
           same column for the previous row, not its diagonal.
        6. After the inner loop finishes, keep the completed current row
           as the previous row. Python assignment shares the list; creating
           a fresh current row next time keeps the rows separate. Position
           0 remains 0 to represent an empty reversed_text prefix.
        7. Return the previous row at size after all original prefixes are
           processed. For "bbbab", the reverse is "babbb" and the LCS
           length is 4, matching the palindrome "bbbb". For "agbdba", the
           palindrome "abdba" has length 5 after skipping 'g'.

    Time Complexity:
        O(n ** 2), where n is len(text). Each original prefix requires
        initializing and filling a row with constant work per entry.

    Space Complexity:
        O(n) for the two rows and reversed_text, excluding the input.
        At most two rows are needed at once; other variables use constant space.
    """
    # Step 1: Initialize LCS lengths for an empty original prefix.
    size: int = len(text)
    prev_lcs_palindrome_len_dp: list[int] = [0] * (size + 1)
    # Step 2: Compare the original string with its reverse.
    reversed_text: str = text[::-1]
    # Step 3: Build a fresh row for each original prefix, left to right.
    for index1 in range(1, size + 1):
        curr_lcs_palindrome_len_dp: list[int] = [0] * (size + 1)
        for index2 in range(1, size + 1):
            # Step 4: A match extends the previous diagonal answer.
            if text[index1 - 1] == reversed_text[index2 - 1]:
                curr_lcs_palindrome_len_dp[index2] = (
                    1 + prev_lcs_palindrome_len_dp[index2 - 1]
                )
            else:
                # Step 5: Compare current-left with previous-same-column.
                curr_lcs_palindrome_len_dp[index2] = max(
                    curr_lcs_palindrome_len_dp[index2 - 1],
                    prev_lcs_palindrome_len_dp[index2],
                )
        # Step 6: Keep the completed row for the next original prefix.
        prev_lcs_palindrome_len_dp = curr_lcs_palindrome_len_dp

    # Step 7: Read the answer for the full string and full reverse.
    return prev_lcs_palindrome_len_dp[size]


def solve() -> None:
    # Sample from the question.
    text = "bbbab"
    expected = 4
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character.
    text = "a"
    expected = 1
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single alphabet endpoint.
    text = "z"
    expected = 1
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two equal characters.
    text = "aa"
    expected = 2
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two different characters.
    text = "az"
    expected = 1
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Odd palindrome.
    text = "racecar"
    expected = 7
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Even palindrome.
    text = "abba"
    expected = 4
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All characters different.
    text = "abcde"
    expected = 1
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All characters identical.
    text = "aaaaaa"
    expected = 6
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Palindrome requires skipping a character.
    text = "agbdba"
    expected = 5
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Even palindrome inside a larger string.
    text = "cbbd"
    expected = 2
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimal subsequence skips the middle interruption.
    text = "bbbab"
    expected = 4
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the first character.
    text = "xabba"
    expected = 4
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Skip the last character.
    text = "abbax"
    expected = 4
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Matching endpoints with inner gaps.
    text = "abca"
    expected = 3
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several optimal subsequences.
    text = "abcda"
    expected = 3
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Nonadjacent repeated characters.
    text = "axbycza"
    expected = 3
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating characters.
    text = "ababab"
    expected = 5
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two separated repeated-character groups.
    text = "aaabbb"
    expected = 3
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated groups around a middle group.
    text = "aabbbaa"
    expected = 7
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer example with several gaps.
    text = "character"
    expected = 5
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum length already palindromic.
    text = "a" * 1000
    expected = 1000
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum length with two distinct groups.
    text = "a" * 500 + "b" * 500
    expected = 500
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum alternating string.
    text = "ab" * 500
    expected = 999
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum length with unmatched ending.
    text = "a" * 999 + "z"
    expected = 999
    result = longest_palindromic_subsequence_tabulation(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized tabulation: longest palindromic subsequence length.
    text = "bbbab"
    expected = 4
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 1: longest palindromic subsequence.
    text = "bbbab"
    expected = 4
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 2: longest palindromic subsequence.
    text = "a"
    expected = 1
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 3: longest palindromic subsequence.
    text = "z"
    expected = 1
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 4: longest palindromic subsequence.
    text = "aa"
    expected = 2
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 5: longest palindromic subsequence.
    text = "az"
    expected = 1
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 6: longest palindromic subsequence.
    text = "racecar"
    expected = 7
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 7: longest palindromic subsequence.
    text = "abba"
    expected = 4
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 8: longest palindromic subsequence.
    text = "abcde"
    expected = 1
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 9: longest palindromic subsequence.
    text = "aaaaaa"
    expected = 6
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 10: longest palindromic subsequence.
    text = "agbdba"
    expected = 5
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 11: longest palindromic subsequence.
    text = "cbbd"
    expected = 2
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 12: longest palindromic subsequence.
    text = "bbbab"
    expected = 4
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 13: longest palindromic subsequence.
    text = "xabba"
    expected = 4
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 14: longest palindromic subsequence.
    text = "abbax"
    expected = 4
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 15: longest palindromic subsequence.
    text = "abca"
    expected = 3
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 16: longest palindromic subsequence.
    text = "abcda"
    expected = 3
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 17: longest palindromic subsequence.
    text = "axbycza"
    expected = 3
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 18: longest palindromic subsequence.
    text = "ababab"
    expected = 5
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 19: longest palindromic subsequence.
    text = "aaabbb"
    expected = 3
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 20: longest palindromic subsequence.
    text = "aabbbaa"
    expected = 7
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 21: longest palindromic subsequence.
    text = "character"
    expected = 5
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 22: longest palindromic subsequence.
    text = "a" * 1000
    expected = 1000
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 23: longest palindromic subsequence.
    text = "a" * 500 + "b" * 500
    expected = 500
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 24: longest palindromic subsequence.
    text = "ab" * 500
    expected = 999
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized case 25: longest palindromic subsequence.
    text = "a" * 999 + "z"
    expected = 999
    result = longest_palindromic_subsequence_tabulation_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
