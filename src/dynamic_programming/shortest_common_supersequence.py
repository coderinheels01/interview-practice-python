"""Shortest Common Supersequence

Difficulty: Hard (LeetCode 1092 version)

Problem Statement:
    Given strings text1 and text2, return a shortest string that contains
    both inputs as subsequences. If multiple shortest answers exist,
    return any one of them; alphabetical ordering is not required.

    A subsequence keeps characters in their original relative order but
    may have gaps. For example, "ace" is a subsequence of "abcde".
    The returned supersequence must preserve every character of each input
    in order. A character position in the result may serve both inputs.

    Return the actual shortest string, rather than its length or the
    characters common to the two inputs. The inputs do not have to appear
    as consecutive blocks in the result.

Constraints (matching LeetCode 1092 version):
    1 <= len(text1), len(text2) <= 1000
    Both strings contain only lowercase English letters.

Sample:
    text1 = "abac"
    text2 = "cab"
    Output: "cabac"
    Removing the first 'c' gives text1, "abac". Removing the final 'a'
    and 'c' gives text2, "cab". No shorter string contains both inputs
    as subsequences.

Additional Examples (added for practice):
    1. Identical strings:
        text1 = "python"
        text2 = "python"
        Output: "python"
        The same positions serve both inputs, so nothing needs to be added.

    2. One input is already a subsequence of the other:
        text1 = "ace"
        text2 = "abcde"
        Output: "abcde"
        The longer input already contains every character of the shorter
        input in the correct order.

    3. No shared characters:
        text1 = "ab"
        text2 = "xy"
        Example output: "abxy"
        All four characters are needed. Other shortest answers such as
        "axby" are also valid because both input orders are preserved.

    4. Repeated characters:
        text1 = "aaa"
        text2 = "aa"
        Output: "aaa"
        Three copies of 'a' are sufficient to contain both inputs.

    5. Multiple shortest answers:
        text1 = "ab"
        text2 = "ba"
        Output: "aba" or "bab"
        Either length-3 string contains both inputs as subsequences.
        A length-2 string cannot preserve both conflicting orders.

Sources:
    https://www.youtube.com/watch?v=xElxAuBcvsU
    https://leetcode.com/problems/shortest-common-supersequence/
    The statement, constraints, and sample follow LeetCode 1092.
    Additional examples are included for practice.
"""


def shortest_common_supersequence_tabulation(text1: str, text2: str) -> str:
    """Return one shortest string containing both inputs as subsequences.

    Parameters:
        text1: A nonempty string of lowercase English letters.
        text2: A nonempty string of lowercase English letters.
        Each string has at most 1000 characters.

    Returns:
        A shortest common supersequence preserving every character of each
        input in its original order. Gaps are allowed. Any shortest answer
        is acceptable; alphabetical ordering is not guaranteed. Neither
        input is modified, and this function returns rather than prints.

    Approach:
        Longest Common Subsequence (LCS) via Bottom-Up Dynamic Programming
        with Shortest Common Supersequence Reconstruction.

        1. Allocate lcs_len_dp with size1 + 1 rows and size2 + 1 columns.
           Each cell stores the LCS length for text1[:index1] and
           text2[:index2]. Row 0 and column 0 stay zero for empty prefixes.
        2. Fill the table for increasing prefix lengths. Matching final
           characters extend the diagonal answer by 1; mismatches take the
           maximum of above and left. An LCS identifies the most characters
           that can be shared by both inputs in one result, giving shortest
           possible length size1 + size2 - LCS_length.
        3. Start reconstruction at [size1][size2] and create an empty result
           list. These are valid final table indexes because the extra row
           and column represent empty prefixes. String character indexes
           are one less than the corresponding table prefix lengths.
        4. If the current characters match, append the character once and
           decrease both indexes. This one output position serves both
           inputs and avoids duplicating a shared character.
        5. Otherwise, follow the larger neighboring LCS answer. If left is
           strictly larger than above, append text2[index2 - 1] and move
           left. Otherwise, append text1[index1 - 1] and move up. Unlike
           reconstructing only an LCS, retain the unmatched character too:
           the output must contain all original characters. Ties move up
           in this implementation; either direction can give a shortest
           answer. Following the LCS preserves maximum possible sharing.
        6. When either prefix is exhausted, append all remaining characters
           from the other prefix, moving backward. They cannot be matched
           with anything in the exhausted prefix, but must still appear.
        7. Join result and reverse the joined string because reconstruction
           collects characters from the end toward the beginning. For
           "abac" and "cab", the list collects ['c', 'a', 'b', 'a', 'c'];
           joining and reversing produces "cabac". Both input orders are
           preserved, with shared characters included only once.

    Time Complexity:
        O(m * n), where m and n are the input lengths. Filling the table
        dominates O(m + n) reconstruction, joining, and reversal.

    Space Complexity:
        O(m * n) for the table, plus O(m + n) for the result list and
        strings created by joining and reversal, excluding the inputs.
    """
    # Step 1: Allocate LCS lengths for all prefix pairs.
    size1: int = len(text1)
    size2: int = len(text2)
    lcs_len_dp: list[list[int]] = [[0] * (size2 + 1) for _ in range(size1 + 1)]

    # Step 2: Compute the shared subsequence lengths used during reconstruction.
    for index1 in range(1, size1 + 1):
        for index2 in range(1, size2 + 1):
            if text1[index1 - 1] == text2[index2 - 1]:
                lcs_len_dp[index1][index2] = 1 + lcs_len_dp[index1 - 1][index2 - 1]
            else:
                lcs_len_dp[index1][index2] = max(
                    lcs_len_dp[index1 - 1][index2], lcs_len_dp[index1][index2 - 1]
                )

    # Step 3: Start at the final table cell and build the answer backward.
    index1: int = size1
    index2: int = size2
    result: list[str] = []

    while index1 > 0 and index2 > 0:
        if text1[index1 - 1] == text2[index2 - 1]:
            # Step 4: Include a shared character once and consume both positions.
            result.append(text1[index1 - 1])
            index1 -= 1
            index2 -= 1
        else:
            # Step 5: Keep the unmatched character while following the better LCS.
            if lcs_len_dp[index1][index2 - 1] > lcs_len_dp[index1 - 1][index2]:
                result.append(text2[index2 - 1])
                index2 -= 1
            else:
                result.append(text1[index1 - 1])
                index1 -= 1

    # Step 6: Include every remaining character from either unexhausted prefix.
    while index1 > 0:
        result.append(text1[index1 - 1])
        index1 -= 1

    while index2 > 0:
        result.append(text2[index2 - 1])
        index2 -= 1

    # Step 7: Join and reverse the characters collected from end to beginning.
    result_str: str = "".join(result)

    return result_str[::-1]


def solve() -> None:
    # Sample from the question; this example has a unique shortest answer.
    text1 = "abac"
    text2 = "cab"
    expected = "cabac"
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")

    # Single shared character; accept any shortest answer containing both input subsequences.
    text1 = 'a'
    text2 = 'a'
    expected = 1
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Single different characters; accept any shortest answer containing both input subsequences.
    text1 = 'a'
    text2 = 'z'
    expected = 2
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Identical strings; accept any shortest answer containing both input subsequences.
    text1 = 'python'
    text2 = 'python'
    expected = 6
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Second input is a subsequence; accept any shortest answer containing both input subsequences.
    text1 = 'abcde'
    text2 = 'ace'
    expected = 5
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # First input is a subsequence; accept any shortest answer containing both input subsequences.
    text1 = 'ace'
    text2 = 'abcde'
    expected = 5
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # No shared characters; accept any shortest answer containing both input subsequences.
    text1 = 'abc'
    text2 = 'xyz'
    expected = 6
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Repeated characters; accept any shortest answer containing both input subsequences.
    text1 = 'aaaa'
    text2 = 'aa'
    expected = 4
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Repeated characters in longer second input; accept any shortest answer containing both input subsequences.
    text1 = 'aa'
    text2 = 'aaaa'
    expected = 4
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Conflicting orders; accept any shortest answer containing both input subsequences.
    text1 = 'ab'
    text2 = 'ba'
    expected = 3
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Repeated prefix and suffix; accept any shortest answer containing both input subsequences.
    text1 = 'abac'
    text2 = 'cab'
    expected = 5
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Common prefix; accept any shortest answer containing both input subsequences.
    text1 = 'abcx'
    text2 = 'abcy'
    expected = 5
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Common suffix; accept any shortest answer containing both input subsequences.
    text1 = 'xabc'
    text2 = 'yabc'
    expected = 5
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Common middle; accept any shortest answer containing both input subsequences.
    text1 = 'xabcy'
    text2 = 'zabcw'
    expected = 7
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Leftover source prefix; accept any shortest answer containing both input subsequences.
    text1 = 'xyzabc'
    text2 = 'abc'
    expected = 6
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Leftover target prefix; accept any shortest answer containing both input subsequences.
    text1 = 'abc'
    text2 = 'xyzabc'
    expected = 6
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Alternating characters; accept any shortest answer containing both input subsequences.
    text1 = 'ababab'
    text2 = 'bababa'
    expected = 7
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Multiple longest shared subsequences; accept any shortest answer containing both input subsequences.
    text1 = 'abcbdab'
    text2 = 'bdcaba'
    expected = 9
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Separated character groups; accept any shortest answer containing both input subsequences.
    text1 = 'aaabbb'
    text2 = 'bbbaaa'
    expected = 9
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Maximum lengths identical; accept any shortest answer containing both input subsequences.
    text1 = 'a' * 1000
    text2 = 'a' * 1000
    expected = 1000
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Maximum lengths without overlap; accept any shortest answer containing both input subsequences.
    text1 = 'a' * 1000
    text2 = 'z' * 1000
    expected = 2000
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Maximum first and minimum second length; accept any shortest answer containing both input subsequences.
    text1 = 'a' * 999 + 'z'
    text2 = 'z'
    expected = 1000
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Minimum first and maximum second length; accept any shortest answer containing both input subsequences.
    text1 = 'z'
    text2 = 'a' * 999 + 'z'
    expected = 1000
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Maximum lengths with one differing character; accept any shortest answer containing both input subsequences.
    text1 = 'a' * 999 + 'b'
    text2 = 'a' * 999 + 'c'
    expected = 1001
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")

    # Maximum alternating strings; accept any shortest answer containing both input subsequences.
    text1 = 'ab' * 500
    text2 = 'ba' * 500
    expected = 1001
    result = shortest_common_supersequence_tabulation(text1, text2)
    assert isinstance(result, str), f"Expected a string, got {result!r}"
    assert len(result) == expected, f"Expected length {expected}, got {len(result)}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text1), f"Missing {text1!r} in {result!r}"
    result_iterator = iter(result)
    assert all(character in result_iterator for character in text2), f"Missing {text2!r} in {result!r}"
    print(f"Expected length: {expected}")
    print(f"Result: {result!r}")


if __name__ == "__main__":
    solve()
