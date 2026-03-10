from ultralytics import YOLO

# 1. Detection model load panrom
model = YOLO('yolov8n.pt') 

# 2. Training logic
model.train(
    data='dataset/dataset.yaml',   # Inga thaan 'dataset/' nu extra-aa add panni irukkom
    epochs=100, 
    imgsz=640, 
    device='cpu', 
    name='lung_cancer_final'
)

print("Better AI Brain is ready!")