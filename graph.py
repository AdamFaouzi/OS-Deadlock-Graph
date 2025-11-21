class ResourceGraph:
    def __init__(self):
        self.graph = {}
        self.allocated = {}
        
    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = set()
        
    def add_edge(self, src, dest):
        self.add_node(src)
        self.add_node(dest)
        self.graph[src].add(dest)
    
    def remove_edge(self, src, dest):
        if src in self.graph and dest in self.graph[src]:
            self.graph[src].remove(dest)
    
    def detect_cycle(self):
        visited = set()
        rec_stack = set()
        
        def dfs(node):
            visited.add(node)
            rec_stack.add(node)
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    if dfs(neighbor):
                        return True
                elif neighbor in rec_stack:
                    return True
            rec_stack.remove(node)
            return False
        
        for node in self.graph:
            if node not in visited:
                if dfs(node):
                    return True
        return False
    
    #sim functions
    
    def request_resource(self, thread, resource):
        if resource not in self.allocated:
            # Resource is free → assign
            self.assign_resource(resource, thread)
        else:
            # Resource is busy → thread waits
            self.add_edge(thread, resource)
            self.waiting.setdefault(resource, []).append(thread)
            print("{} requests {}".format(thread, resource))

    def assign_resource(self, resource, thread):
        self.allocated[resource] = thread
        self.add_edge(resource, thread)
        print("{} assigned {}".format(resource, thread))
            
    def release_resource(self, thread, resource):
        if self.allocated.get(resource) == thread:
            del self.allocated[resource]
            self.remove_edge(resource,thread) 
            print("{} released {}".format(thread,resource))
        self.remove_edge(thread, resource)