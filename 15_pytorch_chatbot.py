import torch
import torch.nn as nn

class ChatbotModel(nn.Module):

    def __init__(self, input_size, hidden_size, output_size):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, output_size)
        )

    def forward(self, x):
        return self.network(x)


model = ChatbotModel(
    input_size=10,
    hidden_size=20,
    output_size=5
)

print(model)