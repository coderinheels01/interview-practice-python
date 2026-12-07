"""Wildcard Matching

Problem Statement:
    Given a text string and a pattern, return True if the pattern matches
    the whole text from beginning to end. Return False otherwise.

    A regular character in the pattern matches the same character in
    the text. A question mark ("?") matches exactly one character.
    An asterisk ("*") matches zero or more consecutive characters.

Constraints (takeUforward practice version):
    0 <= len(text), len(pattern) <= 200

Original Examples:
    1. text = "xaylmz", pattern = "x?y*z"
       Output: True
       The question mark matches "a", and the asterisk matches "lm".

    2. text = "xyza", pattern = "x*z"
       Output: False
       The final "z" in the pattern would have to match the final text
       character, which is "a".

Added Practice Examples:
    1. text = "dog", pattern = "d*og"
       Output: True
       The asterisk matches zero characters.

    2. text = "do", pattern = "d??"
       Output: False
       After matching "d", two question marks need two characters.
       Only "o" remains.

    3. text = "", pattern = "**"
       Output: True
       Both asterisks match zero characters.

    4. text = "", pattern = "?"
       Output: False
       A question mark needs one character.

Sources:
    https://www.youtube.com/watch?v=ZmlQ3vgAOMo
    https://takeuforward.org/practice/dsa/wildcard-matching
"""


def wildcard_matching_recursion(text: str, pattern: str) -> bool:
    """Check whether pattern matches the entire text.

    Args:
        text: The string to match.
        pattern: The pattern, where `?` matches one character and `*`
            matches zero or more characters.

    Returns:
        True if the pattern matches the entire text, otherwise False.

    The inputs can be empty and are never modified.

    Approach:
        Recursive backtracking

        1. Start at the last character of each string. Each index marks the
           end of the prefix that still needs to match.
        2. If both prefixes are empty, the match succeeds. If only the text
           is empty, every remaining pattern character must be `*`. If only
           the pattern is empty, the match fails.
        3. If the pattern character is `*`, try consuming one text
           character while keeping the star available. If that fails,
           skip the star so it matches zero characters.
        4. If the current characters are equal or the pattern character is
           `?`, move both indices left.
        5. If none of those cases applies, the match fails.

    Time Complexity:
        O((m + 1) * 2 ** (n + m)) is an upper bound, where n is the text
        length and m is the pattern length. Each step can branch twice,
        and a call with no text left can scan up to m pattern characters.

    Space Complexity:
        O(n + m + 1) auxiliary space, excluding the inputs. Each recursive
        call moves at least one index left, which bounds the call stack.
    """
    text_size: int = len(text)
    pattern_size: int = len(pattern)

    def match_texts(text_index: int, pattern_index: int) -> bool:
        # 2. Decide whether the remaining prefixes match if either is empty.
        if text_index < 0 and pattern_index < 0:
            return True

        if text_index < 0 and pattern_index >= 0:
            for index in range(pattern_index + 1):
                if pattern[index] != "*":
                    return False
            return True

        if text_index >= 0 and pattern_index < 0 or text_index < 0 or pattern_index < 0:
            return False

        # 3. Try consuming a text character, then try skipping the star.
        if pattern[pattern_index] == "*":
            return match_texts(
                text_index=text_index - 1, pattern_index=pattern_index
            ) or match_texts(text_index=text_index, pattern_index=pattern_index - 1)

        # 4. Consume one character from each prefix on equality or a question mark.
        if text[text_index] == pattern[pattern_index] or pattern[pattern_index] == "?":
            return match_texts(
                text_index=text_index - 1, pattern_index=pattern_index - 1
            )

        # 5. The current characters cannot match.
        return False

    # 1. Begin at the end of both strings.
    return match_texts(text_index=text_size - 1, pattern_index=pattern_size - 1)


def wildcard_matching_memoization(text: str, pattern: str) -> bool:
    """Check whether pattern matches the entire text using a cache.

    Args:
        text: The string to match.
        pattern: The pattern, where `?` matches one character and `*`
            matches zero or more characters.

    Returns:
        True if the pattern matches the entire text, otherwise False.

    The inputs can be empty and are never modified.

    Approach:
        Top-down dynamic programming (memoization)

        1. Create a cache for pairs of prefix endpoints and start at the last
           character of each string. Entries start as `None`. Python's
           index `-1` uses the extra row or column for an empty prefix.
        2. Return the cached result if this pair has already been checked.
           Both successful and failed matches are saved.
        3. If either prefix is empty, compute and cache the base case.
           Two empty prefixes match. An empty text matches a remaining
           pattern made entirely of stars. A nonempty text needs a pattern.
        4. For a star, first try consuming a text character while keeping the
           star available. If that fails, skip the star so it matches zero
           characters. Store the result.
        5. For equal characters or a question mark, move both indices left
           and store the result. Otherwise, store False.

    Time Complexity:
        O((n + 1) * (m + 1) + m²) is an upper bound, where n is the text
        length and m is the pattern length. Each index pair is computed
        at most once, and the empty-text cases can scan pattern prefixes.

    Space Complexity:
        O((n + 1) * (m + 1)) auxiliary space, excluding the inputs. The cache
        uses this much space, and the call stack uses O(n + m + 1) space.
    """
    text_size: int = len(text)
    pattern_size: int = len(pattern)
    # 1. Reserve an extra row and column for empty prefixes.
    matched_texts_dp: list[list[bool | None]] = [
        [None] * (pattern_size + 1) for _ in range(text_size + 1)
    ]

    def match_texts(text_index: int, pattern_index: int) -> bool:
        # 2. Reuse a previously computed result for these prefixes.
        if matched_texts_dp[text_index][pattern_index] is not None:
            return matched_texts_dp[text_index][pattern_index]

        # 3. Decide and cache the result if either prefix is empty.
        if text_index < 0 and pattern_index < 0:
            matched_texts_dp[text_index][pattern_index] = True
            return matched_texts_dp[text_index][pattern_index]

        if text_index < 0 and pattern_index >= 0:
            for index in range(pattern_index + 1):
                if pattern[index] != "*":
                    matched_texts_dp[text_index][pattern_index] = False
                    return matched_texts_dp[text_index][pattern_index]

            matched_texts_dp[text_index][pattern_index] = True
            return matched_texts_dp[text_index][pattern_index]

        if text_index >= 0 and pattern_index < 0 or text_index < 0 or pattern_index < 0:
            matched_texts_dp[text_index][pattern_index] = False
            return matched_texts_dp[text_index][pattern_index]

        # 4. Try consuming a text character, then try skipping the star.
        if pattern[pattern_index] == "*":
            matched_texts_dp[text_index][pattern_index] = match_texts(
                text_index=text_index - 1, pattern_index=pattern_index
            ) or match_texts(text_index=text_index, pattern_index=pattern_index - 1)
            return matched_texts_dp[text_index][pattern_index]

        # 5. Consume a matching pair or cache a mismatch.
        if text[text_index] == pattern[pattern_index] or pattern[pattern_index] == "?":
            matched_texts_dp[text_index][pattern_index] = match_texts(
                text_index=text_index - 1, pattern_index=pattern_index - 1
            )
            return matched_texts_dp[text_index][pattern_index]

        matched_texts_dp[text_index][pattern_index] = False
        return matched_texts_dp[text_index][pattern_index]

    # 1. Start with both full strings.
    return match_texts(text_size - 1, pattern_size - 1)


def wildcard_matching_tabulation(text: str, pattern: str) -> bool:
    """Check whether pattern matches the entire text using a table.

    Args:
        text: The string to match.
        pattern: The pattern, where `?` matches one character and `*`
            matches zero or more characters.

    Returns:
        True if the pattern matches the entire text, otherwise False.

    Either input may be empty. The function only changes its local table.

    Approach:
        Bottom-up dynamic programming (tabulation)

        1. Create a table where row i and column j record whether the
           first i text characters match the first j pattern characters.
           Start with False in every cell and mark two empty prefixes True.
        2. Scan each pattern prefix to fill its cell in the first row.
           An empty text matches only prefixes made entirely of stars.
        3. After updating each first-row cell, set the first column below
           it to False because an empty pattern cannot match nonempty text.
        4. In that same iteration, fill the interior from top to bottom
           and left to right. For a star, use the cell above to consume a
           text character or the cell to the left to skip the star. For
           equal characters or a question mark, use the diagonal cell
           because both characters are consumed. Mismatches stay False.
        5. Return the bottom-right cell, which compares the full strings.

    Time Complexity:
        O((n + 1) * (m + 1) ** 2) in the worst case, where n is the text
        length and m is the pattern length. The outer loop scans a pattern
        prefix and refills the entire table interior for each pattern character.

    Space Complexity:
        O((n + 1) * (m + 1)) auxiliary space, excluding the inputs. The table
        stores one Boolean for each pair of prefix lengths.
    """
    text_size: int = len(text)
    pattern_size: int = len(pattern)
    # 1. Allocate one cell for each pair of prefix lengths.
    matched_texts_dp: list[list[bool]] = [
        [False] * (pattern_size + 1) for _ in range(text_size + 1)
    ]

    matched_texts_dp[0][0] = True

    # 2. Check which pattern prefixes can match empty text.
    for pattern_index in range(1, pattern_size + 1):
        flag: bool = True
        for index in range(1, pattern_index + 1):
            if pattern[index - 1] != "*":
                flag = False
                break
        matched_texts_dp[0][pattern_index] = flag

        # 3. An empty pattern cannot match a nonempty text prefix.
        for text_index in range(1, text_size + 1):
            matched_texts_dp[text_index][0] = False

        # 4. Refill the interior after updating the first row.
        for text_index in range(1, text_size + 1):
            for pattern_index in range(1, pattern_size + 1):
                # A star can consume a text character or match zero characters.
                if pattern[pattern_index - 1] == "*":
                    matched_texts_dp[text_index][pattern_index] = (
                        matched_texts_dp[text_index - 1][pattern_index]
                        or matched_texts_dp[text_index][pattern_index - 1]
                    )

                # A literal match or question mark consumes both characters.
                elif (
                    text[text_index - 1] == pattern[pattern_index - 1]
                    or pattern[pattern_index - 1] == "?"
                ):
                    matched_texts_dp[text_index][pattern_index] = matched_texts_dp[
                        text_index - 1
                    ][pattern_index - 1]

    # 5. Read the match result for the full text and pattern.
    return matched_texts_dp[text_size][pattern_size]


def wildcard_matching_tabulation_space_optimized(text: str, pattern: str) -> bool:
    """Check whether pattern matches the entire text using two table rows.

    Args:
        text: The string to match.
        pattern: The pattern, where `?` matches one character and `*`
            matches zero or more characters.

    Returns:
        True if the pattern matches the entire text, otherwise False.

    Either input may be empty. The function only changes its local rows.

    Approach:
        Bottom-up dynamic programming with rolling rows

        1. Create the row for empty text. Column j represents the first j
           pattern characters. Set column zero to True and scan each
           nonempty prefix to check whether every character is a star.
        2. For each new text character, create a fresh row filled with
           False. Column zero stays False because an empty pattern cannot
           match a nonempty text prefix.
        3. Fill the row from left to right. For a star, the previous row at
           the same column represents consuming one text character. The
           current row one column left represents matching zero characters.
           A literal match or question mark uses the previous row one
           column left, since both characters are consumed. Other cells
           stay False.
        4. Make the completed row the previous row for the next iteration.
           Once all text characters are processed, the last column gives
           the result for the full pattern.

    Time Complexity:
        O(m² + n * (m + 1) + 1), where n is the text length and m is the
        pattern length. Scanning all pattern prefixes can take O(m²)
        time, and each text character requires one row of m + 1 entries.

    Space Complexity:
        O(m + 1) auxiliary space, excluding the inputs. The previous and
        current rows each hold m + 1 Boolean values.
    """
    text_size: int = len(text)
    pattern_size: int = len(pattern)
    # 1. Initialize the row for empty text by scanning each pattern prefix.
    prev_matched_texts_dp: list[bool] = [False] * (pattern_size + 1)

    prev_matched_texts_dp[0] = True

    for pattern_index in range(1, pattern_size + 1):
        flag: bool = True
        for index in range(1, pattern_index + 1):
            if pattern[index - 1] != "*":
                flag = False
                break
        prev_matched_texts_dp[pattern_index] = flag

    # 2. Create a row for each nonempty text prefix.
    for text_index in range(1, text_size + 1):
        curr_matched_texts_dp: list[bool] = [False] * (pattern_size + 1)
        # 3. Fill the row using the cells above, to the left, and diagonally above.
        for pattern_index in range(1, pattern_size + 1):
            if pattern[pattern_index - 1] == "*":
                curr_matched_texts_dp[pattern_index] = (
                    prev_matched_texts_dp[pattern_index]
                    or curr_matched_texts_dp[pattern_index - 1]
                )

            elif (
                text[text_index - 1] == pattern[pattern_index - 1]
                or pattern[pattern_index - 1] == "?"
            ):
                curr_matched_texts_dp[pattern_index] = prev_matched_texts_dp[
                    pattern_index - 1
                ]
        # 4. Carry the completed row forward.
        prev_matched_texts_dp = curr_matched_texts_dp

    return prev_matched_texts_dp[pattern_size]


def solve() -> None:
    text = "xaylmz"
    pattern = "x?y*z"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "xyza"
    pattern = "x*z"
    expected = False
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dot"
    expected = False
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "d?g"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "do"
    pattern = "d??"
    expected = False
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "d*og"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*dog"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog*"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "d**g"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "d**z"
    expected = False
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "ababa"
    pattern = "*ba*ba"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "*"
    pattern = "?"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "*"
    pattern = "?*"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "*"
    pattern = "*?"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = ""
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "**"
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "*?"
    expected = False
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a"
    pattern = ""
    expected = False
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "?" * 200
    expected = True
    result = wildcard_matching_recursion(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "xaylmz"
    pattern = "x?y*z"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = ""
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a"
    pattern = ""
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "?"
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "**"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "*?"
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dot"
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a"
    pattern = "?"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "aa"
    pattern = "?"
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "do"
    pattern = "d??"
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "d*og"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*dog"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog*"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "abc"
    pattern = "a**c"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "ababa"
    pattern = "*ba*ba"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "xyza"
    pattern = "x*z"
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "*"
    pattern = "?*"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "?" * 200
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "*"
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "*" * 200
    expected = True
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "b" + "*" * 199
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "a*"
    expected = False
    result = wildcard_matching_memoization(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "xaylmz"
    pattern = "x?y*z"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = ""
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a"
    pattern = ""
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "?"
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "**"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "a*"
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dot"
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a"
    pattern = "?"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "aa"
    pattern = "?"
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "do"
    pattern = "d??"
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*dog"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "d*og"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog*"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "abc"
    pattern = "a**c"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "ababa"
    pattern = "*ba*ba"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "*"
    pattern = "?*"
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "xyza"
    pattern = "x*z"
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "?" * 200
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "?" * 199
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "*" * 200
    expected = True
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "b" + "*" * 199
    expected = False
    result = wildcard_matching_tabulation(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "xaylmz"
    pattern = "x?y*z"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = ""
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a"
    pattern = ""
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "?"
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "**"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "a*"
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dot"
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a"
    pattern = "?"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "aa"
    pattern = "?"
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "do"
    pattern = "d??"
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*dog"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "d*og"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "dog*"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "abc"
    pattern = "a**c"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "ababa"
    pattern = "*ba*ba"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "dog"
    pattern = "*"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "*"
    pattern = "?*"
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "xyza"
    pattern = "x*z"
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "?" * 200
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "?" * 199
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = ""
    pattern = "*" * 200
    expected = True
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    text = "a" * 200
    pattern = "b" + "*" * 199
    expected = False
    result = wildcard_matching_tabulation_space_optimized(text, pattern)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
