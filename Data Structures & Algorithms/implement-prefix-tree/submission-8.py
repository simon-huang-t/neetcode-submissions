class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = True

    def find_node(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                return None
            node = node.children[c]
        return node

    def search(self, word: str) -> bool:
        # node = self.root
        # for c in word:
        #     if c not in node.children:
        #         return False
        #     node = node.children[c]
        # return node.is_end
        node = self.find_node(word)
        return False if not node else node.is_end
        

    def startsWith(self, prefix: str) -> bool:
        # node = self.root
        # for c in prefix:
        #     if c not in node.children:
        #         return False
        #     node = node.children[c]
        # return True
        node = self.find_node(prefix)
        return False if not node else True
        