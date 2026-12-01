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
    pass


def solve() -> None:
    # Sample from the question; this example has a unique longest answer.
    text1 = "abcde"
    text2 = "ace"
    expected = "ace"
    result = print_longest_common_subsequence(text1, text2)
    assert result == expected, f"Expected {expected!r}, got {result!r}"
    print(f"Expected: {expected!r}")
    print(f"Result: {result!r}")


if __name__ == "__main__":
    solve()
