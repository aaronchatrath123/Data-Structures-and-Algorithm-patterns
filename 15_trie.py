# ============================================================
# PATTERN: TRIE (Prefix Tree)
# ============================================================
#
# WHAT IS IT?
# A TRIE is a tree where each node represents ONE CHARACTER,
# and a path from root to a node spells out a prefix or word.
# It's the go-to data structure for string PREFIX problems.
#
# WHY USE IT OVER A HASHSET?
# - HashSet can check if a word EXISTS in O(1)
# - Trie can check if a PREFIX EXISTS and find all words
#   starting with a prefix, which a HashSet can't do efficiently
#
# STRUCTURE:
# Each node has:
#   - children: dict of {character: TrieNode}
#   - is_end: bool marking if this node completes a word
#
# WHEN TO USE IT?
# - Autocomplete / search suggestions
# - Checking if any word in a list is a prefix of another
# - Wildcard matching
# - Word search in a grid with a word dictionary
# - Keywords: "prefix", "autocomplete", "starts with",
#   "word dictionary", "replace words"
#
# MENTAL MODEL:
# Think of a phone book where you navigate letter by letter.
# Type 'c' → see all entries starting with 'c'.
# Type 'ca' → see all entries starting with 'ca'. Etc.
#
# ============================================================
# IMPLEMENTATION: Trie with insert, search, startsWith
# ============================================================

class TrieNode:
    def __init__(self):
        self.children = {}   # {char: TrieNode}
        self.is_end = False  # marks end of a complete word


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()   # create node if it doesn't exist
            node = node.children[char]              # move to the child
        node.is_end = True   # mark the last character as end of word

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False   # character not found → word not in trie
            node = node.children[char]
        return node.is_end    # must end at a word boundary

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True   # prefix exists (don't need is_end)

trie = Trie()
trie.insert("apple")
print(trie.search("apple"))      # True
print(trie.search("app"))        # False (no word "app" inserted)
print(trie.starts_with("app"))   # True  (prefix exists)
trie.insert("app")
print(trie.search("app"))        # True  (now it's a word)


# ============================================================
# CLASSIC APPLICATION 1: Replace Words
# Replace each word in a sentence with its shortest root from a dictionary
# ============================================================

def replace_words(dictionary: list[str], sentence: str) -> str:
    # Build a trie of all root words
    trie = Trie()
    for root in dictionary:
        trie.insert(root)

    def find_root(word):
        node = trie.root
        for i, char in enumerate(word):
            if char not in node.children:
                return word   # no root found, return original word
            node = node.children[char]
            if node.is_end:
                return word[:i+1]   # found the shortest root!
        return word

    return ' '.join(find_root(word) for word in sentence.split())

print(replace_words(["cat","bat","rat"], "the cattle was rattled by the battery"))
# → "the cat was rat by the bat"


# ============================================================
# CLASSIC APPLICATION 2: Word Search II
# Find all words from a dictionary that exist in a 2D grid.
# Much more efficient than running word_search for each word separately.
# ============================================================

def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    # Build trie from all target words
    root = TrieNode()
    for word in words:
        node = root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        # Optionally store the word at the end node to avoid reconstructing it
        node.word = word  # type: ignore

    rows, cols = len(board), len(board[0])
    result = []

    def dfs(r, c, node):
        char = board[r][c]
        if char not in node.children:
            return
        next_node = node.children[char]

        if next_node.is_end:
            result.append(next_node.word)  # type: ignore
            next_node.is_end = False   # avoid duplicates

        board[r][c] = '#'   # mark visited
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#':
                dfs(nr, nc, next_node)
        board[r][c] = char  # restore

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)

    return result

board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
print(find_words(board, ["oath","pea","eat","rain"]))   # → ["eat", "oath"]


# ============================================================
# CLASSIC APPLICATION 3: Trie with wildcard search
# '.' matches any single character (like regex)
# ============================================================

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return node.is_end

            char = word[i]
            if char == '.':
                # Try ALL possible children
                return any(dfs(child, i+1) for child in node.children.values())
            else:
                if char not in node.children:
                    return False
                return dfs(node.children[char], i+1)

        return dfs(self.root, 0)

wd = WordDictionary()
wd.add_word("bad")
wd.add_word("dad")
wd.add_word("mad")
print(wd.search("pad"))   # False
print(wd.search("bad"))   # True
print(wd.search(".ad"))   # True  (matches bad, dad, mad)
print(wd.search("b.."))   # True  (matches bad)


# ============================================================
# PRACTICE QUESTIONS — try these yourself!
# ============================================================
#
# EASY:
# 1. Implement the basic Trie (insert, search, startsWith).
#    (LeetCode #208) — already shown above. Can you do it from memory?
#
# 2. Given a list of strings, find all strings that are prefixes
#    of other strings in the list.
#
# MEDIUM:
# 3. Longest Word in Dictionary: find the longest word in words[]
#    such that every prefix of the word is also in words[].
#    (LeetCode #720) — insert all words, then DFS/BFS the trie.
#
# 4. Map Sum Pairs: implement insert(key, val) and sum(prefix) where
#    sum returns total value of all keys starting with prefix.
#    (LeetCode #677) — store values at end nodes, sum during traversal.
#
# HARDER:
# 5. Maximum XOR of Two Numbers: find the pair with max XOR.
#    (LeetCode #421) — build a BINARY trie (bits), then for each
#    number greedily choose the opposite bit to maximize XOR.
#
# 6. Word Squares: find all sets of words that form a word square
#    (row i == column i). (LeetCode #425)
#    Hint: backtracking + trie to find words starting with a given prefix.
#
