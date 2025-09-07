# this is the prototype of my model say's how does it work 

import numpy as np
import questions
options = 4
next_breath_node = 3

next_breath_node_names = ["science", "commerce","pure_science"]
    
np.random.seed()
question_1 = np.random.rand(4,3)     # actually we will be having 4 question so we need 4 prob_vector that means the weigths d_array should be generated 4 times
question_2 = np.random.rand(4,3)     # actually we will be having 4 question so we need 4 prob_vector that means the weigths d_array should be generated 4 times
question_3 = np.random.rand(4,3)     # actually we will be having 4 question so we need 4 prob_vector that means the weigths d_array should be generated 4 times
question_4 = np.random.rand(4,3)     # actually we will be having 4 question so we need 4 prob_vector that means the weigths d_array should be generated 4 times

collected_option = questions.qust()   

colleted_weigths = np.array([0,0,0])  ## thsi is the matrics which contains the chooen vector from option 
colleted_weigths = np.vstack([colleted_weigths, question_1[collected_option[0],:]])
colleted_weigths = np.vstack([colleted_weigths, question_2[collected_option[1],:]])
colleted_weigths = np.vstack([colleted_weigths, question_3[collected_option[2],:]])
colleted_weigths = np.vstack([colleted_weigths, question_4[collected_option[3],:]])

print(colleted_weigths)

def next_node_prob():

    option_weigth = np.sum(colleted_weigths, axis = 0) / 4
    print(option_weigth)
    max_arg = np.argmax(option_weigth)
    next_node = next_breath_node_names[max_arg]
    print(next_node)
    return next_node


if __name__ == "__main__":
    print()
    next_node_prob()