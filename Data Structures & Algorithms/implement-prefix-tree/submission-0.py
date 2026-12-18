class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        head = self.root
        for l in word:
            if l not in head.children:
                head.children[l] = TrieNode()
            head = head.children[l]
        head.end = True

    def search(self, word: str) -> bool:
        head = self.root
        for l in word:
            if l in head.children:
                head = head.children[l]
            else:
                return False
        return head.end
        
    def startsWith(self, prefix: str) -> bool:
        head = self.root
        for l in prefix:
            if l in head.children:
                head = head.children[l]
            else:
                return False
        return True
        
        