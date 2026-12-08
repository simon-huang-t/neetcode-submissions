class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = defaultdict(set)
        for word in words:
            for c in word:
                graph[c]
        n = len(words)
        for i in range(n - 1):
            w1, w2 = words[i], words[i + 1]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ''
            for c1, c2 in zip(w1, w2):
                if c1 != c2:
                    graph[c1].add(c2)
                    break
        # DFS topological sort
        visited = {}
        res = []
        def dfs(node):
            if node in visited:
                return visited[node] == 2
            visited[node] = 1
            for nei in graph[node]:
                if not dfs(nei):
                    return False
            visited[node] = 2
            res.append(node)
            return True
        for node in graph:
            if node not in visited:
                if not dfs(node):
                    return ''
        return ''.join(reversed(res))