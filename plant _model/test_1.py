import torch
import torch.nn as nn
import torch.nn.functional as F

# -----------------------
# Plant Model with Shared Embedding
# -----------------------
class PlantModel(nn.Module):
    def __init__(self, num_options=4, emb_dim=16):
        super().__init__()
        # Each answer option (1-4) gets an embedding
        self.option_emb = nn.Embedding(num_options, emb_dim)

        # Dictionary to store embeddings for each child node
        self.child_embs = nn.ModuleDict()

    def add_node(self, node_name, child_names, emb_dim=16):
        """
        For each node, create embeddings for its children
        """
        self.child_embs[node_name] = nn.Embedding(len(child_names), emb_dim)
        self.child_embs[node_name].child_names = child_names  # attach names for reference

    def forward(self, node_name, answers):
        """
        answers: tensor of shape (num_questions,) with values in {0,1,2,3}
        node_name: current node to predict next child
        """
        # Get option embeddings for selected answers
        opt_vecs = self.option_emb(answers)   # shape (num_questions, emb_dim)
        answer_vec = opt_vecs.mean(dim=0)     # aggregate into single vector (emb_dim,)

        # Get child embeddings for this node
        child_vecs = self.child_embs[node_name].weight  # shape (num_children, emb_dim)

        # Similarity (dot product)
        scores = torch.matmul(child_vecs, answer_vec)

        return scores  # logits over children


# -----------------------
# Example usage
# -----------------------
if __name__ == "__main__":
    model = PlantModel(num_options=4, emb_dim=16)

    # Example node: "science"
    children = ["computer_science", "biology", "pure_science", "phycial_edu/bio"]
    model.add_node("science", children, emb_dim=16)

    # Fake answers from 4 questions (options 0-3)
    answers = torch.tensor([1, 2, 0, 3])  # example user choices

    # Forward pass
    scores = model("science", answers)  # shape (num_children,)
    probs = F.softmax(scores, dim=-1)

    print("Scores:", scores)
    print("Probabilities:", probs)
    print("Predicted child:", children[torch.argmax(probs)])
