import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim

# -----------------------
# Plant Model
# -----------------------
class PlantModel(nn.Module):
    def __init__(self, num_options=4, emb_dim=16):
        super().__init__()
        self.option_emb = nn.Embedding(num_options, emb_dim)
        self.child_embs = nn.ModuleDict()

    def add_node(self, node_name, child_names, emb_dim=16):
        self.child_embs[node_name] = nn.Embedding(len(child_names), emb_dim)
        self.child_embs[node_name].child_names = child_names

    def forward(self, node_name, answers):
        opt_vecs = self.option_emb(answers)        # (num_questions, emb_dim)
        answer_vec = opt_vecs.mean(dim=0)          # (emb_dim,)
        child_vecs = self.child_embs[node_name].weight  # (num_children, emb_dim)
        scores = torch.matmul(child_vecs, answer_vec)   # (num_children,)
        return scores


# -----------------------
# Training Example
# -----------------------
if __name__ == "__main__":
    torch.manual_seed(42)

    # Setup model
    model = PlantModel(num_options=4, emb_dim=16)
    children = ["computer_science", "biology", "pure_science", "phycial_edu/bio"]
    model.add_node("science", children, emb_dim=16)

    optimizer = optim.Adam(model.parameters(), lr=0.01)
    loss_fn = nn.CrossEntropyLoss()

    # Dummy training data: (answers, correct_child_index)
    # Each sample = ([4 question options], correct_child)
    dataset = [
        (torch.tensor([0, 1, 2, 3]), 0),  # computer_science
        (torch.tensor([1, 1, 2, 2]), 1),  # biology
        (torch.tensor([2, 2, 2, 2]), 2),  # pure_science
        (torch.tensor([3, 0, 1, 2]), 3),  # phycial_edu/bio
    ]

    # Training loop
    for epoch in range(50):
        total_loss = 0
        for answers, target in dataset:
            scores = model("science", answers)
            loss = loss_fn(scores.unsqueeze(0), torch.tensor([target]))
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total_loss += loss.item()

        if epoch % 10 == 0:
            print(f"Epoch {epoch}, Loss: {total_loss:.4f}")

    # Test predictions
    test_answers = torch.tensor([0, 1, 2, 3])  # expect "computer_science"
    scores = model("science", test_answers)
    probs = F.softmax(scores, dim=-1)
    pred = torch.argmax(probs).item()
    print("\nTest Prediction:")
    print("Probabilities:", probs.detach().numpy())
    print("Predicted Child:", children[pred])
