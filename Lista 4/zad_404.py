# lista 4 zadanie 4

import networkx as nx
import matplotlib.pyplot as plt
import random
import glob
from PIL import Image

def random_walk(number_of_edges: int, density: float, number_of_frames: int, input_path: str, output_path: str):
    """Funkcja zwracająca błądzenie losowe po losowym grafie"""
    G = nx.random_geometric_graph(number_of_edges, density)
    random_node = random.randint(0,number_of_edges - 1)
    color_map = []
    pos = nx.get_node_attributes(G, "pos")
    nx.draw_networkx_edges(G, pos)

    for _ in range(number_of_edges):
        color_map.append("black")

    # Pętla zmieniająca losową krawędź na czerwono i wybierająca następną, z którą wyjściowa miała wspólną krawędź
    for frame in range(number_of_frames):
        color_map[random_node] = "red"
        nx.draw_networkx_nodes(G, pos, node_color=color_map)
        plt.savefig(f'{input_path}/{frame}.png')
        color_map[random_node] = "black"

        next_node = []
        for i in G.edges(random_node):
            next_node.append(i[1])
        if next_node != []:
            random_node = random.choice(next_node)
    
    # Tworzenie Gif-a z utworzonych plików png
    list_of_frames = []
    for img in glob.glob(root_dir=input_path, pathname="*png"):
        new_frame = Image.open(f'{input_path}/{img}')
        list_of_frames.append(new_frame)

    list_of_frames[0].save(f'{output_path}', format="GIF", append_images=list_of_frames[1:], save_all=True, duration=300)


random_walk(10, 0.5, 40, "Lista 4/Graph_gif", "Lista 4/Random_walk.gif")