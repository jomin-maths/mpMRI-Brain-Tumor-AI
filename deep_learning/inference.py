import torch
from deep_learning.model import GradeCNN

model = GradeCNN()
model.load_state_dict(torch.load("grade_cnn.pt"))
model.eval()

def predict(x):
    with torch.no_grad():
        return torch.softmax(model(x),1)

