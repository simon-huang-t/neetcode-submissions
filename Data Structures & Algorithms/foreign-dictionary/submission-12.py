class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        res = []
        graph = defaultdict(set)
        # indegree = defaultdict(int)
        indegree = {c: 0 for word in words for c in word} # Warning: Syntax and order (first for loop and then 2nd for loop)
        n = len(words)
        
        for i in range(n - 1):
            w1, w2 = words[i], words[i + 1]
            for c1, c2 in zip(w1, w2):

                if w1.startswith(w2) and len(w1) > len(w2): # startswith and not c1 == c2
                    return ''
                if c1 == c2:
                    continue
                if c2 in graph[c1]:
                    break
                if c2 not in graph[c1]: #
                    print("c1=", c1, "c2=", c2)
                    graph[c1].add(c2)
                    indegree[c2] += 1
                    break
                # if c1 in graph[c2]: #wrt wrf wrt 
                #     return ''

        queue = deque([c for c in indegree if indegree[c] == 0])
        while queue:
            node = queue.popleft()
            res.append(node)
            for nei in graph[node]:
                # print('nei=', nei)
                # print('indegree[nei]=', indegree[nei])
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    queue.append(nei)
        if len(indegree) != len(res): #
            return ""
        return ''.join(res)