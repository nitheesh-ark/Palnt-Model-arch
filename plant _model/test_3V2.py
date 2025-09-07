import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim


class PlantModel(nn.Module):
    def __init__(self, num_options=4, emb_dim=16):
        super().__init__()
        self.option_emb = nn.Embedding(num_options, emb_dim)
        self.child_embs = nn.ModuleDict()

    def add_node(self, node_name, child_names, emb_dim=16):
        """Register embeddings for children of a given node"""
        self.child_embs[node_name] = nn.Embedding(len(child_names), emb_dim)
        self.child_embs[node_name].child_names = child_names

    def forward(self, node_name, answers):
        """Predict child scores for a given node"""
        opt_vecs = self.option_emb(answers)        # (num_questions, emb_dim)
        answer_vec = opt_vecs.mean(dim=0)          # (emb_dim,)
        child_vecs = self.child_embs[node_name].weight  # (num_children, emb_dim)
        scores = torch.matmul(child_vecs, answer_vec)   # (num_children,)
        return scores

    def predict_path(self, root, all_answers):
        """
        Traverse the tree from root to leaf
        all_answers: dict {node_name: tensor([answers])}
        """
        path = [root]
        current = root

        while current in self.child_embs:  # while this node has children
            answers = all_answers[current]
            scores = self.forward(current, answers)
            probs = F.softmax(scores, dim=-1)
            choice = torch.argmax(probs).item()
            next_node = self.child_embs[current].child_names[choice]
            path.append(next_node)
            current = next_node

        return path


# -----------------------
# Example usage
# -----------------------
if __name__ == "__main__":
    torch.manual_seed(42)

    model = PlantModel(num_options=4, emb_dim=16)

    # Define tree
    model.add_node("12th", ["science", "commerce"])
    model.add_node("science", ["computer_science", "biology"])
    model.add_node("computer_science", ["AIML", "cyber_security"])

    # Example answers for each node
    all_answers = {
        "12th": torch.tensor([0, 1, 2, 3]),
        "science": torch.tensor([1, 1, 2, 2]),
        "computer_science": torch.tensor([0, 2, 1, 3]),
    }

    # Predict career path starting from "12th"
    predicted_path = model.predict_path("12th", all_answers)
    print("Predicted Career Path:", " → ".join(predicted_path))
