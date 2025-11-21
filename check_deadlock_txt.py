import graph

rg = graph.ResourceGraph()

with open("OS-Deadlock-Graph/assignment.txt","r") as file:
    for line in file:
        line = line.strip()
        parts = line.split()
        if len(parts)!=3:
            continue
        a, action, b = line.split()
        if action == "requests":
            rg.request_resource(a, b)
        elif action == "assigned":
            if b not in rg.allocated:
                rg.assign_resource(b, a)
            else:
                rg.request_resource(a, b)
            
    if rg.detect_cycle():
        print("Deadlock detected!")
    else:
        print("No deadlock.")