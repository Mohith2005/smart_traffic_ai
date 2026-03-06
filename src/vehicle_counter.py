from src.lane_detection import LaneDetector

class VehicleCounter:
    def __init__(self, frame_width, frame_height):
        self.lane_detector = LaneDetector(frame_width, frame_height)
        self.reset_counts()

    def reset_counts(self):
        self.counts = {
            "Lane1": 0,
            "Lane2": 0,
            "Lane3": 0,
            "Lane4": 0
        }
        self.emergency_lanes = []

    def count_vehicles(self, detections):
        self.reset_counts()
        
        for det in detections:
            bbox = det['bbox']
            is_emergency = det['is_emergency']
            
            lane = self.lane_detector.get_lane(bbox)
            self.counts[lane] += 1
            
            if is_emergency and lane not in self.emergency_lanes:
                self.emergency_lanes.append(lane)
                
        return self.counts, self.emergency_lanes
