from ultralytics import YOLO

class VehicleDetector:
    def __init__(self, model_path='models/yolov8n.pt'):
        try:
            self.model = YOLO(model_path)
            # COCO classes for vehicles:
            # 2: car, 3: motorcycle, 5: bus, 7: truck
            # Note: COCO doesn't explicitly have ambulance/fire truck, we'll map them 
            # generally to trucks/vans (7, 2) in basic models, 
            # but ideally, a fine-tuned model would have specific classes.
            # We will use class ID 2 for car, 3 for moto, 5 for bus, 7 for truck.
            self.target_classes = [2, 3, 5, 7]
            self.emergency_classes = ['ambulance', 'fire truck', 'police car'] # Conceptual classes
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model = None

    def detect(self, frame):
        if self.model is None:
            return []
            
        # Run inference
        results = self.model(frame, classes=self.target_classes, verbose=False)
        
        detections = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Bounding box coordinates: x1, y1, x2, y2
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cls = int(box.cls[0])
                conf = float(box.conf[0])
                
                # Default to basic COCO mappings
                class_name = self.model.names[cls]
                
                # *MOCK* Emergency Vehicle Logic for Demonstration
                # In a real scenario, a custom trained YOLO model would output these classes directly.
                # Here, we randomly assign ~5% of trucks (7) to be an ambulance or fire truck 
                # to demonstrate the priority logic if needed, or rely on a custom model.
                import random
                if class_name == 'truck' and random.random() < 0.02:
                    class_name = random.choice(['ambulance', 'fire truck'])
                
                is_emergency = class_name in self.emergency_classes
                
                detections.append({
                    'bbox': (x1, y1, x2, y2),
                    'class_name': class_name,
                    'confidence': conf,
                    'is_emergency': is_emergency
                })
                
        return detections
