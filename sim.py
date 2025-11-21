import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from graph import ResourceGraph  # your class

# Example events
events = [
    ("T1", "requests", "R1"),
    ("R1", "assigned", "T2"),
    ("T2", "requests", "R2"),
    ("R2", "assigned", "T1"),
]

rg = ResourceGraph()
G = nx.DiGraph()
current_frame = [0]  # use a list so we can modify inside callback

fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.2)  # leave space for button

def draw_graph():
    ax.clear()
    # Update NetworkX graph from ResourceGraph
    G.clear()
    for src, neighbors in rg.graph.items():
        for dest in neighbors:
            G.add_edge(src, dest)
    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color='lightblue', arrowsize=20, ax=ax)
    if rg.detect_cycle():
        ax.set_title("⚠ Deadlock detected!", color='red')
    else:
        ax.set_title("No Deadlock")

def next_event(event=None):
    if current_frame[0] >= len(events):
        print("End of events")
        return
    a, action, b = events[current_frame[0]]
    if action == "requests":
        rg.request_resource(a, b)
    elif action == "assigned":
        if b not in rg.allocated:
            rg.assign_resource(b, a)
        else:
            rg.request_resource(a, b)
    current_frame[0] += 1
    draw_graph()
    plt.draw()

# Button setup
ax_next = plt.axes([0.8, 0.05, 0.1, 0.075])  # x, y, width, height
btn_next = Button(ax_next, 'Next')
btn_next.on_clicked(next_event)

# Initial draw
draw_graph()
plt.show()
