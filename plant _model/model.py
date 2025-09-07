import numpy as np 
import hierarchy
import questions as q
print("sucessfully imported ")

## no of itration is equal to depth of the tree to get final prediction 
road_map = []
options = 4
plant = hierarchy.plant()
current_node = "science"

next_breath_nodes = plant[current_node]


def node(plant, current_node):
    import questions as q
    vector_dim = len(plant[current_node])

    total_questions_weigths= [np.random.rand(options,vector_dim) for _ in range(4)]
    colleted_weigths = np.array(np.zeros(vector_dim))
    print(colleted_weigths)
    
    selecteed_option = q.qust()
    print(selecteed_option)

    for i, questions in enumerate(total_questions_weigths):
        colleted_weigths = np.vstack([colleted_weigths, questions[selecteed_option[i]-1,:]])
    return colleted_weigths

current_node_weigths = node(plant, current_node)  # ---> after each itration this value should be updated  
print(current_node_weigths)

def new_plant(node):
    option_weigth = np.sum(node, axis = 0) / 4
    print(option_weigth)
    max_arg = np.argmax(option_weigth)
    road_map.append(next_breath_nodes[max_arg])

if __name__ == "__main__":
    print()
    new_plant(current_node_weigths)
    print(road_map)

    

