import torch
import pandas as pd
from torch.utils.data import DataLoader
from deep_learning.dataset import BrainMRIDataset
from deep_learning.model import GradeCNN

df = pd.read_csv("data/clinical.csv")

dataset = BrainMRIDataset(df, "data/raw")
loader = DataLoader(dataset, batch_size=2, shuffle=True)

model = GradeCNN().cuda()
opt = torch.optim.Adam(model.parameters(), lr=1e-4)
loss_fn = torch.nn.CrossEntropyLoss()

for epoch in range(20):
    for x,y in loader:
        x,y = x.cuda(), y.cuda()
        opt.zero_grad()
        loss = loss_fn(model(x), y)
        loss.backward()
        opt.step()

    print(f"Epoch {epoch} Loss {loss.item():.4f}")

torch.save(model.state_dict(), "grade_cnn.pt")

