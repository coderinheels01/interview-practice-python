"""Minimum Insertions to Make a String Palindrome

Difficulty: Hard (LeetCode 1312 version)

Problem Statement:
    Given a string text, return the minimum number of character insertions
    needed to make it a palindrome. In one operation, insert one character
    anywhere: at the beginning, at the end, or between existing characters.

    A palindrome reads the same forward and backward, such as "aba" or
    "abba". You may insert characters, but you cannot delete, replace, or
    rearrange the original characters. They must remain in their original
    relative order in the resulting string.

    Return only the minimum insertion count, rather than the resulting
    palindrome. Multiple palindromes may achieve the same minimum count.
    An already palindromic string needs zero insertions.

Constraints (matching LeetCode 1312 version):
    1 <= len(text) <= 500
    text contains only lowercase English letters.

Sample:
    text = "zzazz"
    Output: 0
    The string already reads the same in both directions.

Additional Examples (added for practice):
    1. Insert characters inside the string:
        text = "mbadm"
        Output: 2
        Insert 'd' between 'b' and 'a' to get "mbdadm", then insert 'b'
        before the last 'm' to get "mbdadbm", a palindrome.
        One insertion is insufficient.

    2. Two different characters:
        text = "ab"
        Output: 1
        Append 'a' to form "aba", or insert 'b' at the start to form "bab".

    3. All characters are different:
        text = "abcd"
        Output: 3
        Append 'c', 'b', and 'a' to obtain "abcdcba".
        Three insertions are necessary to mirror the unmatched characters.

    4. Matching outer characters with an inner mismatch:
        text = "abca"
        Output: 1
        Insert 'b' before the final 'a' to form "abcba".

    5. A single character:
        text = "z"
        Output: 0
        A one-character string is already a palindrome.

Sources:
    https://www.youtube.com/watch?v=xPBLEj41rFU
    https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/
    The statement, constraints, and sample follow the matching LeetCode 1312
    version. Additional examples are included for practice.
"""


def minimum_insertions_to_make_string_palindrome(text: str) -> int:
    """Return the minimum insertions needed to make text a palindrome.

    Parameters:
        text: A nonempty string of lowercase English letters, at most
            500 characters long.

    Returns:
        The fewest single-character insertions anywhere in text needed
        to make it read the same forward and backward. Existing characters
        cannot be deleted, replaced, or rearranged. Return 0 if text is
        already a palindrome. The input is not modified and the resulting
        palindrome is not constructed.

    Approach:
        Longest Common Subsequence (LCS) via Bottom-Up Dynamic Programming.

        1. Record the string length and reverse text with text[::-1]. The
           LCS length of text and its reverse equals the longest palindromic
           subsequence length. A palindrome keeps the same order when read
           backward, so it can be selected from both strings. This equality
           concerns the optimal length; reconstructing an arbitrary LCS
           does not necessarily produce a palindrome.
        2. Allocate lcs_palindrome_len_dp with size + 1 rows and columns.
           Each cell [index1][index2] stores the LCS length for the prefixes
           text[:index1] and reversed_text[:index2]. Initialize cells to 0;
           row 0 and column 0 represent empty prefixes with no matches.
        3. Visit prefix lengths from 1 through size for both strings.
           Character positions are one less than those prefix lengths.
           Earlier rows and columns are already available when needed.
        4. If the final characters match, store 1 plus the previous diagonal
           cell, extending the best answer for both shorter prefixes.
        5. Otherwise, store the maximum of the cell above and the cell to
           the left. These choices skip a character from either prefix
           while finding a subsequence. This skipping only computes which
           original characters can form the palindromic core; it does not
           delete any characters from the final string.
        6. Return size minus the final LCS length. Keep a longest palindromic
           subsequence as the core and insert counterparts for characters
           outside it. This achieves one insertion per outside character;
           fewer insertions cannot preserve all original characters in a
           palindrome. For "mbadm", a core is "mam" of length 3. Two
           characters lie outside it, so 5 - 3 = 2 insertions suffice, giving
           for example "mbdadbm". If the whole string is already a
           palindrome, the core has length size and the answer is 0.

    Time Complexity:
        O(n ** 2), where n is len(text). Initializing and filling the table
        takes constant work per cell; reversing the string takes O(n) time.

    Space Complexity:
        O(n ** 2) for the table, plus O(n) for reversed_text, excluding the
        input. Other variables use constant additional space.
    """
    # Step 1: Compare text with its reverse to obtain the palindrome-core length.
    size: int = len(text)
    reversed_text: str = text[::-1]
    # Step 2: Initialize LCS answers, including empty prefixes.
    lcs_palindrome_len_dp: list[list[int]] = [[0] * (size + 1) for _ in range(size + 1)]

    # Step 3: Build answers for increasing prefix lengths.
    for index1 in range(1, size + 1):
        for index2 in range(1, size + 1):
            # Step 4: A matching pair extends the previous diagonal answer.
            if text[index1 - 1] == reversed_text[index2 - 1]:
                lcs_palindrome_len_dp[index1][index2] = (
                    1 + lcs_palindrome_len_dp[index1 - 1][index2 - 1]
                )
            else:
                # Step 5: Keep the longer core after skipping from either prefix.
                lcs_palindrome_len_dp[index1][index2] = max(
                    lcs_palindrome_len_dp[index1 - 1][index2],
                    lcs_palindrome_len_dp[index1][index2 - 1],
                )

    # Step 6: Each character outside the longest palindromic core needs a counterpart.
    return size - lcs_palindrome_len_dp[size][size]


def minimum_insertions_to_make_string_palindrome_space_optimized(text: str) -> int:
    """Return the minimum palindrome insertions using two rows of LCS values.

    Parameters:
        text: A nonempty string of lowercase English letters, at most
            500 characters long.

    Returns:
        The fewest single-character insertions anywhere in text that make
        it read the same forward and backward. Original characters cannot
        be deleted, replaced, or rearranged. Return 0 for a palindrome.
        The input is not modified and the resulting palindrome is not built.

    Approach:
        Longest Common Subsequence (LCS) via Bottom-Up Dynamic Programming
        with Space Optimization.

        1. Record size and reverse text with text[::-1]. The LCS length of
           text and its reverse equals its longest palindromic subsequence
           length. This gives the length of a palindromic core to preserve;
           the function does not reconstruct an LCS or a palindrome.
        2. Allocate prev_lcs_palindrome_len_dp with size + 1 zero entries.
           Positions represent prefix lengths of reversed_text. Initially,
           the original prefix is empty, so every LCS length is 0.
        3. For each longer prefix of text, allocate a fresh current row.
           Visit reversed_text prefixes left to right. The previous row
           describes text[:index1 - 1], while the current row describes
           text[:index1]. Column index2 represents reversed_text[:index2].
           Position 0 stays 0 because an empty prefix has no matches.
        4. If the final characters match, store 1 plus the previous row at
           index2 - 1. This extends the diagonal answer without those final
           characters. Character access subtracts 1 from each prefix length.
        5. Otherwise, store the maximum of the previous row at index2 and
           the current row at index2 - 1. These alternatives skip a character
           from one prefix while finding the core. The current left entry
           is already filled by the inner loop. Skipping here identifies
           the core; it does not delete characters from the final string.
        6. After completing the row, assign it to the previous row. Python
           assignment shares the list rather than copying it. Allocating a
           fresh current row next time keeps the two rows separate. Earlier
           rows are no longer needed, reducing storage from a square table.
        7. Return size minus the final LCS length. Each original character
           outside a longest palindromic core needs an inserted counterpart.
           Keeping that core achieves this count, and fewer insertions
           cannot preserve all original characters in a palindrome. For
           "mbadm", the core "mam" has length 3, so 5 - 3 = 2 insertions
           suffice, producing for example "mbdadbm". An already palindromic
           string has a full-length core and needs 0 insertions.

    Time Complexity:
        O(n ** 2), where n is len(text). Each original prefix requires
        initializing and filling a row with constant work per entry.

    Space Complexity:
        O(n) for the two rows and reversed_text, excluding the input.
        At most two rows are needed at once; other variables use constant space.
    """
    # Step 1: Use the LCS with the reverse to measure a palindromic core.
    size: int = len(text)
    reversed_text: str = text[::-1]
    # Step 2: Initialize answers for an empty original prefix.
    prev_lcs_palindrome_len_dp: list[int] = [0] * (size + 1)

    # Step 3: Build a fresh row for each longer original prefix.
    for index1 in range(1, size + 1):
        curr_lcs_palindrome_len_dp: list[int] = [0] * (size + 1)
        for index2 in range(1, size + 1):
            # Step 4: Matching characters extend the previous diagonal answer.
            if text[index1 - 1] == reversed_text[index2 - 1]:
                curr_lcs_palindrome_len_dp[index2] = (
                    1 + prev_lcs_palindrome_len_dp[index2 - 1]
                )
            else:
                # Step 5: Compare skipping from the original or reversed prefix.
                curr_lcs_palindrome_len_dp[index2] = max(
                    prev_lcs_palindrome_len_dp[index2],
                    curr_lcs_palindrome_len_dp[index2 - 1],
                )
        # Step 6: Keep this completed row for the next original prefix.
        prev_lcs_palindrome_len_dp = curr_lcs_palindrome_len_dp

    # Step 7: Insert a counterpart for each character outside the longest core.
    return size - prev_lcs_palindrome_len_dp[size]


def solve() -> None:
    # Sample from the question.
    text = "zzazz"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single character.
    text = "a"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Single alphabet endpoint.
    text = "z"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two equal characters.
    text = "aa"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Two different characters.
    text = "az"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Odd palindrome.
    text = "racecar"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Even palindrome.
    text = "abba"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All characters identical.
    text = "aaaaaa"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # All characters different.
    text = "abcde"
    expected = 4
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert characters inside the string.
    text = "mbadm"
    expected = 2
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Longer example.
    text = "leetcode"
    expected = 5
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Matching endpoints with an inner mismatch.
    text = "abca"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unmatched first character.
    text = "xabba"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Unmatched last character.
    text = "abbax"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated characters around a mismatch.
    text = "bbbab"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Even internal palindrome.
    text = "cbbd"
    expected = 2
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One deletion exposes a long palindrome.
    text = "agbdba"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alternating characters.
    text = "ababab"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Separated repeated groups.
    text = "aaabbb"
    expected = 3
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several optimal palindromes.
    text = "abcda"
    expected = 2
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Repeated groups form a palindrome.
    text = "aabbbaa"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Alphabet in ascending order.
    text = "abcdefghijklmnopqrstuvwxyz"
    expected = 25
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum length already palindromic.
    text = "a" * 500
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum length with two distinct groups.
    text = "a" * 250 + "b" * 250
    expected = 250
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum alternating string.
    text = "ab" * 250
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum length with unmatched ending.
    text = "a" * 499 + "z"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum odd-center palindrome.
    text = "a" * 249 + "bb" + "a" * 249
    expected = 0
    result = minimum_insertions_to_make_string_palindrome(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Space optimized version: two insertions are needed.
    text = "mbadm"
    expected = 2
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 1: minimum insertions to form a palindrome.
    text = "zzazz"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 2: minimum insertions to form a palindrome.
    text = "a"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 3: minimum insertions to form a palindrome.
    text = "z"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 4: minimum insertions to form a palindrome.
    text = "aa"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 5: minimum insertions to form a palindrome.
    text = "az"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 6: minimum insertions to form a palindrome.
    text = "racecar"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 7: minimum insertions to form a palindrome.
    text = "abba"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 8: minimum insertions to form a palindrome.
    text = "aaaaaa"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 9: minimum insertions to form a palindrome.
    text = "abcde"
    expected = 4
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 10: minimum insertions to form a palindrome.
    text = "mbadm"
    expected = 2
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 11: minimum insertions to form a palindrome.
    text = "leetcode"
    expected = 5
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 12: minimum insertions to form a palindrome.
    text = "abca"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 13: minimum insertions to form a palindrome.
    text = "xabba"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 14: minimum insertions to form a palindrome.
    text = "abbax"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 15: minimum insertions to form a palindrome.
    text = "bbbab"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 16: minimum insertions to form a palindrome.
    text = "cbbd"
    expected = 2
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 17: minimum insertions to form a palindrome.
    text = "agbdba"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 18: minimum insertions to form a palindrome.
    text = "ababab"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 19: minimum insertions to form a palindrome.
    text = "aaabbb"
    expected = 3
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 20: minimum insertions to form a palindrome.
    text = "abcda"
    expected = 2
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 21: minimum insertions to form a palindrome.
    text = "aabbbaa"
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 22: minimum insertions to form a palindrome.
    text = "abcdefghijklmnopqrstuvwxyz"
    expected = 25
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 23: minimum insertions to form a palindrome.
    text = "a" * 500
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 24: minimum insertions to form a palindrome.
    text = "a" * 250 + "b" * 250
    expected = 250
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 25: minimum insertions to form a palindrome.
    text = "ab" * 250
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 26: minimum insertions to form a palindrome.
    text = "a" * 499 + "z"
    expected = 1
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Optimized case 27: minimum insertions to form a palindrome.
    text = "a" * 249 + "bb" + "a" * 249
    expected = 0
    result = minimum_insertions_to_make_string_palindrome_space_optimized(text)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
