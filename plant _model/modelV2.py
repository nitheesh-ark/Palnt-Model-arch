import numpy as np 
import hierarchy
import questions as q
print("sucessfully imported ")

class Plant_model:
    
    def __init__(self):

        self.road_map = []
        self.plant = hierarchy.plant()
        self.options = 4

    
    def node(self, current):
        import questions as q
        vector_dim = len(self.plant[current])
        self.next_breath_node = self.plant[current]
        np.random.seed(123)
        total_questions_weigths= [np.random.rand(self.options,vector_dim) for _ in range(4)]
        colleted_weigths = np.array(np.zeros(vector_dim))
        print(colleted_weigths)
        
        selecteed_option = q.qust()
        print(selecteed_option)

        for i, questions in enumerate(total_questions_weigths):
            colleted_weigths = np.vstack([colleted_weigths, questions[selecteed_option[i]-1,:]])
        
        return colleted_weigths
    

    def new_plant(self, node_weigths):
        option_weigth = np.sum(node_weigths, axis = 0) / 4
        print(option_weigth)
        max_arg = np.argmax(option_weigth)
        print(self.next_breath_node[max_arg])
        self.road_map.append(self.next_breath_node[max_arg]) 



if __name__ == "__main__":

    try:
        initial = "12th"
        plant = Plant_model()
        for _ in range(7):
            weigths = plant.node(initial)
            plant.new_plant(weigths)
            initial = plant.road_map[-1]

    except Exception as e:
        print("error : message ", e)
     

    print("road map for your careeare",plant.road_map)
    