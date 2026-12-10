class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        res = []
        graph = defaultdict(set)
        indegree = {c: 0 for word in words for c in word}
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            if w1.startswith(w2) and len(w1) > len(w2):
                return ''
            for c1, c2 in zip(w1, w2):
                if c1 != c2:
                    if c2 not in graph[c1]:
                        graph[c1].add(c2)
                        indegree[c2] += 1
                    break
        queue = deque([c for c in indegree if indegree[c] == 0])
        while queue:
            node = queue.popleft()
            res.append(node)
            for nei in graph[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    queue.append(nei)
        if len(res) != len(indegree):
            return ''
        return ''.join(res)