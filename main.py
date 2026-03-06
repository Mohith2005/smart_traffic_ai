import cv2
import threading
import time

from src.detection import VehicleDetector
from src.vehicle_counter import VehicleCounter
from src.signal_controller import SignalController
from simulation.traffic_simulation import Simulator

def vision_thread_func(simulator: Simulator, video_path: str):
    cap = cv2.VideoCapture(video_path)
    
    # Check if camera opened successfully
    if not cap.isOpened():
        print(f"Error opening video stream or file: {video_path}")
        return

    # Use first frame to initialize dimension-dependent modules
    ret, frame = cap.read()
    if not ret:
        print("Failed to read the first frame.")
        return
        
    height, width, _ = frame.shape
    
    detector = VehicleDetector('models/yolov8n.pt')
    counter = VehicleCounter(width, height)
    signal_ctrl = SignalController()

    prev_time = time.time()
    
    while cap.isOpened() and simulator.running:
        ret, frame = cap.read()
        if not ret:
            # Loop the video if it's a file
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
            
        current_time = time.time()
        fps = 1 / (current_time - prev_time) if current_time > prev_time else 0
        prev_time = current_time

        # 1. Detection
        # Downscale for faster inference if necessary
        # frame_resized = cv2.resize(frame, (640, 480))
        detections = detector.detect(frame)
        
        # 2. Counting
        counts, emergency_lanes = counter.count_vehicles(detections)
        
        # 3. Adaptive Signal Control
        signals, active_lane, is_emergency = signal_ctrl.update(counts, emergency_lanes)
        
        # 4. Push to Simulator
        simulator.update_ai_state(counts, signals, active_lane, is_emergency, fps)
        
        # 5. Native OpenCV Visualization (Optional, but nice to have)
        # Draw Quadrant Lines
        cv2.line(frame, (width//2, 0), (width//2, height), (255, 255, 255), 2)
        cv2.line(frame, (0, height//2), (width, height//2), (255, 255, 255), 2)
        
        # Draw Bounding Boxes
        for det in detections:
            x1, y1, x2, y2 = det['bbox']
            label = det['class_name']
            
            color = (0, 0, 255) if det['is_emergency'] else (255, 0, 0)
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, label, (x1, max(y1-10, 0)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        # Draw Stats
        cv2.putText(frame, f"FPS: {fps:.1f}", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow('YOLO AI Analysis', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()
    simulator.running = False


if __name__ == "__main__":
    # Choose video source: 'data/traffic_video.mp4' or 0 for webcam
    video_source = 'data/traffic_video.mp4' 
    
    sim = Simulator()
    
    # Start vision AI in a separate thread so it doesn't block Pygame rendering loop
    vision_thread = threading.Thread(target=vision_thread_func, args=(sim, video_source))
    vision_thread.daemon = True
    vision_thread.start()
    
    # Start Pygame rendering in main thread (required by Pygame)
    sim.run()

