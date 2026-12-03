"""Edit Distance

Difficulty: Medium (LeetCode 72 version)

Problem Statement:
    Find the fewest single-letter edits needed to turn word1 into word2.
    Each edit costs 1 and can insert a letter anywhere, delete an existing
    letter, or replace an existing letter with a different letter.
    Return 0 if the strings already match.

Constraints:
    0 <= len(word1), len(word2) <= 500
    Both strings contain only lowercase English letters.

Original Examples:
    1. word1 = "horse", word2 = "ros"
       Output: 3
       Replace "h" with "r" to get "rorse", delete the second "r" to get
       "rose", then delete "e" to get "ros".

    2. word1 = "intention", word2 = "execution"
       Output: 5
       One sequence of five single-letter edits is
       intention → inention → enention → exention → exection → execution.

Added Practice Examples:
    1. word1 = "", word2 = "dog"
       Output: 3
       Insert each of the three letters in order.

    2. word1 = "dog", word2 = "do"
       Output: 1
       Delete the final "g".

    3. word1 = "cat", word2 = "cot"
       Output: 1
       Replace "a" with "o".

    4. word1 = "sun", word2 = "sun"
       Output: 0
       The words already match.

Sources:
    https://www.youtube.com/watch?v=fJaKO8FbDdo
    https://leetcode.com/problems/edit-distance/
"""


def edit_distance_recursion(word1: str, word2: str) -> int:
    """Return the minimum number of edits needed to turn word1 into word2.

    Parameters:
        word1: Source string.
        word2: Target string.
        Both strings may be empty and can contain up to 500 lowercase
        English letters under the problem constraints.

    Returns:
        The minimum number of single-letter insertions, deletions, and
        replacements. Neither input is modified.

    Approach:
        1. Start at the last letter of each word. The helper counts the
           edits needed to turn the source prefix ending at index1 into
           the target prefix ending at index2. A negative index means
           that prefix is empty.
        2. If the source prefix is empty, insert all index2 + 1 remaining
           target letters. If the target prefix is empty, delete all
           index1 + 1 remaining source letters.
        3. If the last letters match, keep them for free and move both
           indexes left. For "dog" and "dig", matching "g" leaves "do"
           and "di" to compare.
        4. If the last letters differ, try three edits at cost 1 each.
           Inserting the last target letter uses up that target position,
           so move only index2 left. Deleting the last source letter uses
           up that source position, so move only index1 left. Replacing
           the source letter with the target letter uses both positions,
           so move both indexes left. Return the smallest total cost.

    Time Complexity:
        O(3 ** (m + n)) as a worst-case upper bound for lengths m and n.
        Each mismatch can make three calls, and every call reduces at
        least one prefix length. Repeated subproblems are recomputed,
        making this version impractical for long inputs with many mismatches.

    Space Complexity:
        O(m + n) extra space for the recursive call stack. A long branch
        can reach Python's recursion limit even within the input constraints.
    """
    size1: int = len(word1)
    size2: int = len(word2)

    def calculate_distance(index1: int, index2: int) -> int:
        # Step 2 - Insert or delete the whole remaining prefix.
        if index1 < 0:
            return index2 + 1

        if index2 < 0:
            return index1 + 1

        # Step 3 - Keep matching letters at no cost.
        if word1[index1] == word2[index2]:
            return calculate_distance(index1=index1 - 1, index2=index2 - 1)

        # Step 4 - Try each edit and take the smallest total.
        insert: int = 1 + calculate_distance(index1=index1, index2=index2 - 1)
        delete: int = 1 + calculate_distance(index1=index1 - 1, index2=index2)
        replace: int = 1 + calculate_distance(index1=index1 - 1, index2=index2 - 1)

        return min(insert, delete, replace)

    # Step 1 - Begin with the last letter of each word.
    return calculate_distance(index1=size1 - 1, index2=size2 - 1)


def edit_distance_memoization(word1: str, word2: str) -> int:
    """Return the minimum number of edits needed to turn word1 into word2.

    Parameters:
        word1: Source string of 0 to 500 lowercase English letters.
        word2: Target string of 0 to 500 lowercase English letters.

    Returns:
        The minimum number of single-letter insertions, deletions, and
        replacements. Identical words require 0 edits. Neither input is
        modified.

    Approach:
        Top-down dynamic programming (memoization).

        1. Allocate a cache filled with -1 to mark unknown distances.
           Each used cell [index1][index2] stores the minimum edit count
           for the prefixes ending at those character positions. Start
           at the last position of each word to compare the full strings.
        2. Handle empty prefixes before accessing the cache. If index1
           is negative, insert all index2 + 1 remaining target letters.
           If index2 is negative, delete all index1 + 1 remaining source
           letters. The extra row and column in the cache are unused.
        3. Return the cached distance if the cell has already been
           computed. A cached 0 means the prefixes already match.
        4. If the last letters match, keep them at zero cost. Move both
           indexes left and cache the distance for the smaller prefixes.
        5. Otherwise, try inserting the last target letter (move index2
           left), deleting the last source letter (move index1 left), or
           replacing the last source letter (move both indexes left).
           Each edit adds 1 to the remaining distance. Cache and return
           the smallest total. For "cat" and "cot", keep the final "t",
           then replace "a" with "o" at cost 1, leaving "c" matched.

    Time Complexity:
        O((m + 1) * (n + 1)) for source length m and target length n.
        Initializing the cache visits every allocated cell, and each
        of the m * n nonempty prefix pairs is computed at most once.

    Space Complexity:
        O((m + 1) * (n + 1)) for the cache and up to O(m + n + 1)
        recursive stack frames. Long branches can reach Python's
        default recursion limit even within the input constraints.
    """
    size1: int = len(word1)
    size2: int = len(word2)

    # Step 1 - Mark the cached distances as unknown.
    distance_dp: list[list[int]] = [[-1] * (size2 + 1) for _ in range(size1 + 1)]

    def calculate_distance(index1: int, index2: int) -> int:
        # Step 2 - Handle empty prefixes before using the cache.
        if index1 < 0:
            return index2 + 1

        if index2 < 0:
            return index1 + 1

        # Step 3 - Reuse a distance already computed for these prefixes.
        if distance_dp[index1][index2] != -1:
            return distance_dp[index1][index2]

        # Step 4 - Keep matching letters for free.
        if word1[index1] == word2[index2]:
            distance_dp[index1][index2] = calculate_distance(
                index1=index1 - 1, index2=index2 - 1
            )
            return distance_dp[index1][index2]

        # Step 5 - Try each edit and cache the cheapest total.
        insert: int = 1 + calculate_distance(index1=index1, index2=index2 - 1)
        delete: int = 1 + calculate_distance(index1=index1 - 1, index2=index2)
        replace: int = 1 + calculate_distance(index1=index1 - 1, index2=index2 - 1)

        distance_dp[index1][index2] = min(insert, delete, replace)

        return distance_dp[index1][index2]

    # Step 1 - Start with both full words.
    result: int = calculate_distance(index1=size1 - 1, index2=size2 - 1)
    return result


def edit_distance_tabulation(word1: str, word2: str) -> int:
    """Return the minimum number of edits needed to turn word1 into word2.

    Parameters:
        word1: Source string of 0 to 500 lowercase English letters.
        word2: Target string of 0 to 500 lowercase English letters.

    Returns:
        The minimum number of single-letter insertions, deletions, and
        replacements. Identical words require 0 edits. Neither input is
        modified.

    Approach:
        Bottom-up dynamic programming (tabulation).

        1. Create a table where cell [index1][index2] holds the minimum
           edit count for the first index1 letters of word1 and the first
           index2 letters of word2. Each index is a prefix length.
        2. Fill column 0 with the source prefix lengths. Turning a
           source prefix into an empty target means deleting every letter.
           Fill row 0 with the target prefix lengths. Turning an empty
           source into a target prefix means inserting every letter.
        3. Fill the remaining cells row by row, from left to right.
           Subtract 1 from each prefix length to find its last letter.
           If the letters match, keep them for free and copy the
           diagonal cell, which gives the cost for both shorter prefixes.
        4. If the letters differ, read the cell above for deletion, the
           cell to the left for insertion, and the diagonal cell for
           replacement. Each cell gives the cost for the prefixes left
           after accounting for that edit. Add 1 to the smallest cost.
           For "dog" and "do", the cell for "dog" and "do" reads the
           zero cost for "do" and "do" above it, then adds 1 to delete "g".
        5. Return the bottom-right cell, which covers both full words.

    Time Complexity:
        O((m + 1) * (n + 1)), where m and n are the word lengths.
        The code initializes the table, fills its two boundaries, and
        computes each of the m * n interior cells in constant time.

    Space Complexity:
        O((m + 1) * (n + 1)) extra space for the table. The remaining
        variables use constant space.
    """
    size1: int = len(word1)
    size2: int = len(word2)

    # Step 1 - Allocate a cell for each pair of prefix lengths.
    distance_dp: list[list[int]] = [[0] * (size2 + 1) for _ in range(size1 + 1)]

    # Step 2 - Count deletions in column 0 and insertions in row 0.
    for index1 in range(size1 + 1):
        distance_dp[index1][0] = index1

    for index2 in range(size2 + 1):
        distance_dp[0][index2] = index2

    # Step 3 - Fill cells in order and keep matching letters for free.
    for index1 in range(1, size1 + 1):
        for index2 in range(1, size2 + 1):
            if word1[index1 - 1] == word2[index2 - 1]:
                distance_dp[index1][index2] = distance_dp[index1 - 1][index2 - 1]
            else:
                # Step 4 - Add one edit to the cheapest neighboring cost.
                delete = distance_dp[index1 - 1][index2]
                insert = distance_dp[index1][index2 - 1]
                replace = distance_dp[index1 - 1][index2 - 1]
                distance_dp[index1][index2] = 1 + min(delete, insert, replace)

    # Step 5 - Read the cost for both full words.
    return distance_dp[size1][size2]


def edit_distance_tabulation_space_optimized(word1: str, word2: str) -> int:
    """Return the minimum number of edits needed to turn word1 into word2.

    Parameters:
        word1: Source string of 0 to 500 lowercase English letters.
        word2: Target string of 0 to 500 lowercase English letters.

    Returns:
        The minimum number of single-letter insertions, deletions, and
        replacements. Identical words require 0 edits. Neither input is
        modified.

    Approach:
        Bottom-up dynamic programming with two rolling rows.

        1. Initialize the previous row for an empty source. Column index2
           holds the cost for the first index2 target letters. Starting
           from an empty source, the cost is index2 insertions.
        2. For each source prefix of length index1, create a current row.
           Set column 0 to index1 because turning that prefix into an
           empty target requires deleting all its letters.
        3. Fill the current row from left to right. Subtract 1 from each
           prefix length to read its last letter. If the letters match,
           copy the previous row's preceding column because keeping the
           matching letter costs zero edits. Otherwise, take the cheapest
           of these three costs and add 1 for the selected edit.
           - Delete from the source: previous row, same column.
           - Insert a target letter: current row, preceding column.
           - Replace a source letter: previous row, preceding column.
           For "dog" and "do", the deletion cost reads the zero for
           "do" and "do" from the previous row, then adds 1 to delete "g".
        4. Promote the current row after all its columns are filled.
           This keeps the previous row available throughout the inner
           loop. Once the source is processed, return the last column
           of the previous row, which gives the cost for both full words.

    Time Complexity:
        O((m + 1) * (n + 1)) for source and target lengths m and n.
        The code initializes the first row, then allocates and fills
        one row of n + 1 entries for each source letter.

    Space Complexity:
        O(n + 1) extra space for the two rows of n + 1 entries each.
        The remaining variables use constant space.
    """
    size1: int = len(word1)
    size2: int = len(word2)

    # Step 1 - Initialize the costs for an empty source.
    prev_distance_dp: list[int] = [0] * (size2 + 1)

    for index2 in range(size2 + 1):
        prev_distance_dp[index2] = index2

    for index1 in range(1, size1 + 1):
        # Step 2 - Set the deletion cost for an empty target.
        curr_distance_dp: list[int] = [0] * (size2 + 1)
        curr_distance_dp[0] = index1
        # Step 3 - Fill the row using the current and previous prefix costs.
        for index2 in range(1, size2 + 1):
            if word1[index1 - 1] == word2[index2 - 1]:
                curr_distance_dp[index2] = prev_distance_dp[index2 - 1]
            else:
                delete = prev_distance_dp[index2]
                insert = curr_distance_dp[index2 - 1]
                replace = prev_distance_dp[index2 - 1]
                curr_distance_dp[index2] = 1 + min(delete, insert, replace)
        # Step 4 - Carry the completed row forward.
        prev_distance_dp = curr_distance_dp
    return prev_distance_dp[size2]


def solve() -> None:
    # word1 = "horse"
    # word2 = "ros"
    # expected = 3
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Both words empty.
    # word1 = ""
    # word2 = ""
    # expected = 0
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert into an empty word.
    # word1 = ""
    # word2 = "dog"
    # expected = 3
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Delete to an empty word.
    # word1 = "dog"
    # word2 = ""
    # expected = 3
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Matching single letters.
    # word1 = "a"
    # word2 = "a"
    # expected = 0
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace a single letter.
    # word1 = "a"
    # word2 = "z"
    # expected = 1
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert at the beginning.
    # word1 = "og"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert in the middle.
    # word1 = "dg"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert at the end.
    # word1 = "do"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Delete a repeated letter.
    # word1 = "book"
    # word2 = "bok"
    # expected = 1
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace a middle letter.
    # word1 = "cat"
    # word2 = "cot"
    # expected = 1
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Several edits are needed.
    # word1 = "intention"
    # word2 = "execution"
    # expected = 5
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert the maximum number of letters.
    # word1 = ""
    # word2 = "z" * 500
    # expected = 500
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Delete the maximum number of letters.
    # word1 = "z" * 500
    # word2 = ""
    # expected = 500
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Identical words at both maximum lengths.
    # word1 = "a" * 500
    # word2 = "a" * 500
    # expected = 0
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace the first letter at both maximum lengths.
    # word1 = "a" * 500
    # word2 = "z" + "a" * 499
    # expected = 1
    # result = edit_distance_recursion(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Sample from the question.
    # word1 = "horse"
    # word2 = "ros"
    # expected = 3
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Both words empty.
    # word1 = ""
    # word2 = ""
    # expected = 0
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert into an empty word.
    # word1 = ""
    # word2 = "dog"
    # expected = 3
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Delete to an empty word.
    # word1 = "dog"
    # word2 = ""
    # expected = 3
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Equal single letters.
    # word1 = "a"
    # word2 = "a"
    # expected = 0
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace a single letter.
    # word1 = "a"
    # word2 = "z"
    # expected = 1
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert at the beginning.
    # word1 = "og"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert in the middle.
    # word1 = "dg"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert at the end.
    # word1 = "do"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Delete a repeated letter.
    # word1 = "book"
    # word2 = "bok"
    # expected = 1
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace a middle letter.
    # word1 = "cat"
    # word2 = "cot"
    # expected = 1
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Swapped letters require two edits.
    # word1 = "ab"
    # word2 = "ba"
    # expected = 2
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Overlapping subproblems across several edits.
    # word1 = "intention"
    # word2 = "execution"
    # expected = 5
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum length against an empty source.
    # word1 = ""
    # word2 = "z" * 500
    # expected = 500
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum length against an empty target.
    # word1 = "z" * 500
    # word2 = ""
    # expected = 500
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Identical words at both maximum lengths.
    # word1 = "a" * 500
    # word2 = "a" * 500
    # expected = 0
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace the first letter at both maximum lengths.
    # word1 = "a" * 500
    # word2 = "z" + "a" * 499
    # expected = 1
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace every letter in two 400-letter words.
    # word1 = "a" * 400
    # word2 = "z" * 400
    # expected = 400
    # result = edit_distance_memoization(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Sample from the question.
    # word1 = "horse"
    # word2 = "ros"
    # expected = 3
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Both words empty.
    # word1 = ""
    # word2 = ""
    # expected = 0
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert into an empty word.
    # word1 = ""
    # word2 = "dog"
    # expected = 3
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Delete to an empty word.
    # word1 = "dog"
    # word2 = ""
    # expected = 3
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Matching single letters.
    # word1 = "a"
    # word2 = "a"
    # expected = 0
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace a single letter.
    # word1 = "a"
    # word2 = "z"
    # expected = 1
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert at the beginning.
    # word1 = "og"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert in the middle.
    # word1 = "dg"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Insert at the end.
    # word1 = "do"
    # word2 = "dog"
    # expected = 1
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Delete a repeated letter.
    # word1 = "book"
    # word2 = "bok"
    # expected = 1
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Replace a middle letter.
    # word1 = "cat"
    # word2 = "cot"
    # expected = 1
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Swapping adjacent letters takes two edits.
    # word1 = "ab"
    # word2 = "ba"
    # expected = 2
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Several edits are needed.
    # word1 = "intention"
    # word2 = "execution"
    # expected = 5
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum target length with an empty source.
    # word1 = ""
    # word2 = "z" * 500
    # expected = 500
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Maximum source length with an empty target.
    # word1 = "z" * 500
    # word2 = ""
    # expected = 500
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Both words match at maximum length.
    # word1 = "a" * 500
    # word2 = "a" * 500
    # expected = 0
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Every letter differs at maximum length.
    # word1 = "a" * 500
    # word2 = "z" * 500
    # expected = 500
    # result = edit_distance_tabulation(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Sample from the question.
    # word1 = "horse"
    # word2 = "ros"
    # expected = 3
    # result = edit_distance_tabulation_space_optimized(word1, word2)
    # assert result == expected, f"Expected {expected}, got {result}"
    # print(f"Expected: {expected}")
    # print(f"Result: {result}")

    # Both words empty.
    word1 = ""
    word2 = ""
    expected = 0
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert into an empty word.
    word1 = ""
    word2 = "dog"
    expected = 3
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Delete to an empty word.
    word1 = "dog"
    word2 = ""
    expected = 3
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Matching single letters.
    word1 = "a"
    word2 = "a"
    expected = 0
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Replace a single letter.
    word1 = "a"
    word2 = "z"
    expected = 1
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert at the beginning.
    word1 = "og"
    word2 = "dog"
    expected = 1
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert in the middle.
    word1 = "dg"
    word2 = "dog"
    expected = 1
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Insert at the end.
    word1 = "do"
    word2 = "dog"
    expected = 1
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Delete a repeated letter.
    word1 = "book"
    word2 = "bok"
    expected = 1
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Replace a middle letter.
    word1 = "cat"
    word2 = "cot"
    expected = 1
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Swapped letters require two edits.
    word1 = "ab"
    word2 = "ba"
    expected = 2
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Several edits are needed.
    word1 = "intention"
    word2 = "execution"
    expected = 5
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum target length with an empty source.
    word1 = ""
    word2 = "z" * 500
    expected = 500
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Maximum source length with an empty target.
    word1 = "z" * 500
    word2 = ""
    expected = 500
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Both words match at maximum length.
    word1 = "a" * 500
    word2 = "a" * 500
    expected = 0
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")

    # Every letter differs at maximum length.
    word1 = "a" * 500
    word2 = "z" * 500
    expected = 500
    result = edit_distance_tabulation_space_optimized(word1, word2)
    assert result == expected, f"Expected {expected}, got {result}"
    print(f"Expected: {expected}")
    print(f"Result: {result}")


if __name__ == "__main__":
    solve()
