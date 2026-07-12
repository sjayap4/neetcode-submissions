class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for letter in word:
            if letter not in cur.children:
                cur.children[letter] = TrieNode()
            cur = cur.children[letter]
        cur.word = True

    def search(self, word: str) -> bool:
        def dfs(index,root):
            cur = root
            for i in range(index,len(word)):
                char = word[i]
                if char == ".":
                    for child in cur.children.values():
                        if dfs(i+1,child):
                            return True
                    return False

                else:
                    if char not in cur.children:
                        return False
                    cur = cur.children[char]
            return cur.word
        
        return dfs(0,self.root)
