def dls(node,goal,limit,path,visited=None):
    if visited is None:
        visited=set()

    if node == goal:
        return path+[node]
    if len(path) == limit:
        return False
    visited.add(node)
    for child in graph.get(node,[]):
        if child not in visited:
            result=dls(child,goal,limit,path+[node],visited)
            if result:
                return result
    return False

def ids(start,goal,depth=10):
    for i in range(depth+1):
        print(f'\n Searching in level {i}')
        result=dls(start,goal,i,[])
        if result:
            print('->'.join(result))
            return True
        print(f' Goal not found in level {i}')
    print("Goal not found !")
    return None
graph = {
'A': ['B', 'C'],
'B': ['D', 'E'],
'C': ['F', 'G'],
'D': [],
'E': ['H'],
'F': [],
'G': [],
'H': []
}
ids('A','H')