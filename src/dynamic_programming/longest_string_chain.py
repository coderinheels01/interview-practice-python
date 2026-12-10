"""DP 45. Longest String Chain

Problem Statement:
    Given a list of words, return the length of the longest word chain
    you can build from them. Each step inserts exactly one letter into
    the preceding word, keeping its existing letters in the same order.
    You may choose words in any order from the input, and a single word
    counts as a chain of length one.

Constraints (LeetCode 1048):
    1 <= len(words) <= 1_000
    1 <= len(words[i]) <= 16
    Each word contains only lowercase English letters.

Original Examples:
    1. Input: words = ["a", "b", "ba", "bca", "bda", "bdca"]
       Output: 4
       One longest chain is a -> ba -> bda -> bdca.

    2. Input: words = ["xbc", "pcxbcf", "xb", "cxbc", "pcxbc"]
       Output: 5
       The chain xb -> xbc -> cxbc -> pcxbc -> pcxbcf uses every word.

    3. Input: words = ["abcd", "dbqca"]
       Output: 1
       Inserting one letter cannot produce dbqca while preserving abcd.

Added Practice Examples:
    1. Input: words = ["a", "a", "ab", "abb"]
       Output: 3
       The chain a -> ab -> abb uses one copy of a.

    2. Input: words = ["a", "abc"]
       Output: 1
       The length gap is two, so these words cannot be adjacent.

    3. Input: words = ["cat", "at", "cart", "a"]
       Output: 4
       The chain a -> at -> cat -> cart inserts letters at different positions.

Sources:
    https://www.youtube.com/watch?v=YY8iBaYcc4g
    https://leetcode.com/problems/longest-string-chain/
"""


def longest_string_chain(words: list[str]) -> int:
    """Return the length of the longest chain formed by one-letter insertions.

    Args:
        words: A nonempty list of words containing lowercase English letters.

    Returns:
        The maximum number of words in a chain.

    Approach:
        Bottom-up dynamic programming with a two-pointer predecessor check.

        1. Sort a copy by word length so every possible predecessor comes
           before the word it can extend. The caller's list keeps its order.
           Set each DP entry to one because a word forms a chain on its own.
        2. In compare_strings, s1 is the candidate longer word and s2 is
           the candidate predecessor. Require s1 to have exactly one extra
           letter. Scan s1 with index1 and advance index2 in s2 only when
           the letters match. If all of s2 matches, it is a predecessor.
           For example, cat matches ct by skipping a in the longer word.
        3. For each word, check all earlier words. When an earlier word
           is a predecessor, try adding one to the chain ending there.
           Keep the largest length in the current word's DP entry.
        4. Track the largest length across all ending words and return it.

    Time Complexity:
        O(n^2 * L), where n is the number of words and L is the maximum
        word length. The loops check each earlier pair, and the two
        pointers take up to O(L) time per pair.

    Space Complexity:
        O(n) auxiliary space, excluding the input. The sorted list and
        the DP table each hold one entry per word.
    """
    # 1. Sort a copy and start with a length-one chain at each word.
    size: int = len(words)
    words = sorted(words, key=len)
    chain_length_dp: list[int] = [1] * size
    max_length: int = 1

    def compare_strings(s1: str, s2: str) -> bool:
        # 2. Check the length gap and match the shorter word in order.
        if len(s1) != len(s2) + 1:
            return False

        index1: int = 0
        index2: int = 0

        while index1 < len(s1) and index2 < len(s2):
            if s1[index1] == s2[index2]:
                index2 += 1
            index1 += 1

        return index2 == len(s2)

    # 3. Extend chains from valid predecessors.
    for index in range(1, size):
        for prev_index in range(index):
            if (
                compare_strings(s1=words[index], s2=words[prev_index])
                and 1 + chain_length_dp[prev_index] > chain_length_dp[index]
            ):
                chain_length_dp[index] = 1 + chain_length_dp[prev_index]

        # 4. Track the longest chain across all ending words.
        max_length = max(max_length, chain_length_dp[index])

    return max_length


def solve() -> None:
    words = ["a", "b", "ba", "bca", "bda", "bdca"]
    expected = 4
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One word at the minimum length.
    words = ["a"]
    expected = 1
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # One word at the maximum length.
    words = ["z" * 16]
    expected = 1
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert at the beginning.
    words = ["cat", "at"]
    expected = 2
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert in the middle.
    words = ["cat", "ct"]
    expected = 2
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert at the end.
    words = ["cat", "ca"]
    expected = 2
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Equal-length duplicates cannot extend a chain.
    words = ["a", "a", "ab", "abb"]
    expected = 3
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Identical words form only a length-one chain.
    words = ["abc", "abc", "abc"]
    expected = 1
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # A gap of two letters prevents a link.
    words = ["a", "abc"]
    expected = 1
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reordering letters prevents a link.
    words = ["abcd", "dbqca"]
    expected = 1
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Choose the better of two valid predecessors.
    words = ["abc", "bc", "ab", "a"]
    expected = 3
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Find a chain in the second original example.
    words = ["xbc", "pcxbcf", "xb", "cxbc", "pcxbc"]
    expected = 5
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Reach the maximum chain length in a maximum-size input.
    words = ["z" * length for length in range(16, 0, -1)] + ["a"] * 984
    expected = 16
    result = longest_string_chain(words)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
