import torch
import torch.nn as nn
import torchvision.models as models

class FishDiseaseModel(nn.Module):
    def __init__(self, num_classes=5):
        super(FishDiseaseModel, self).__init__()
        # Use MobileNetV2 for efficiency
        self.base_model = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.DEFAULT)
        
        # Freeze base model features
        for param in self.base_model.parameters():
            param.requires_grad = False
            
        # Replace the classifier
        num_ftrs = self.base_model.classifier[1].in_features
        self.base_model.classifier = nn.Sequential(
            nn.Dropout(0.2),
            nn.Linear(num_ftrs, num_classes)
        )

    def forward(self, x):
        return self.base_model(x)

def get_model(num_classes=5):
    return FishDiseaseModel(num_classes)
