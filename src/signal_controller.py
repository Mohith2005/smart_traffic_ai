import time

class SignalController:
    def __init__(self):
        self.lanes = ["Lane1", "Lane2", "Lane3", "Lane4"]
        self.signals = {lane: "RED" for lane in self.lanes}
        
        self.active_lane = "Lane1"
        self.signals[self.active_lane] = "GREEN"
        
        self.last_switch_time = time.time()
        self.current_green_duration = 5 # base time
        self.state = "GREEN" # can be GREEN, YELLOW
        self.yellow_duration = 2
        
        self.is_emergency_override = False
        self.emergency_lane = None

    def update(self, lane_counts, emergency_lanes):
        current_time = time.time()
        
        # 1. Handle Emergency Priority
        if emergency_lanes:
            # Pick first emergency lane
            self.emergency_lane = emergency_lanes[0]
            if not self.is_emergency_override:
                print(f"🚨 Emergency Vehicle Detected – Priority Signal Activated for {self.emergency_lane}!")
                self.is_emergency_override = True
                
            self._set_green(self.emergency_lane)
            return self.signals, self.active_lane, self.is_emergency_override
            
        else:
            # Exiting emergency override
            if self.is_emergency_override:
                # Return to normal logic - force evaluate
                self.is_emergency_override = False
                self.emergency_lane = None
                self.state = "YELLOW"
                self.last_switch_time = current_time - self.yellow_duration # force switch to next
            
        # 2. Normal Adaptive Logic
        elapsed = current_time - self.last_switch_time
        
        if self.state == "GREEN":
            if elapsed >= self.current_green_duration:
                # Switch to YELLOW
                self.state = "YELLOW"
                self.signals[self.active_lane] = "YELLOW"
                self.last_switch_time = current_time
                
        elif self.state == "YELLOW":
            if elapsed >= self.yellow_duration:
                # Determine next lane with HIGHEST count
                # If all 0, just do round robin
                max_lane = max(lane_counts, key=lane_counts.get)
                if lane_counts[max_lane] == 0:
                    current_idx = self.lanes.index(self.active_lane)
                    next_lane = self.lanes[(current_idx + 1) % 4]
                else:
                    next_lane = max_lane
                
                # Calculate new green time
                base_time = 5
                vehicle_count = lane_counts[next_lane]
                self.current_green_duration = base_time + vehicle_count
                
                # Switch to GREEN
                self._set_green(next_lane)
                self.state = "GREEN"
                self.last_switch_time = current_time

        return self.signals, self.active_lane, self.is_emergency_override

    def _set_green(self, target_lane):
        for lane in self.lanes:
            if lane == target_lane:
                self.signals[lane] = "GREEN"
            else:
                self.signals[lane] = "RED"
        self.active_lane = target_lane
        
