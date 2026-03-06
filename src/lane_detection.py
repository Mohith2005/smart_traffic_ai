class LaneDetector:
    def __init__(self, frame_width, frame_height):
        self.width = frame_width
        self.height = frame_height
        
        # Define 4 quadrants
        # Lane1: top left
        # Lane2: top right
        # Lane3: bottom left
        # Lane4: bottom right
        self.mid_x = self.width // 2
        self.mid_y = self.height // 2

    def get_lane(self, bbox):
        """
        Input: bbox (x1, y1, x2, y2)
        Output: lane name (Lane1, Lane2, Lane3, Lane4)
        """
        x1, y1, x2, y2 = bbox
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2
        
        if center_x < self.mid_x and center_y < self.mid_y:
            return "Lane1"
        elif center_x >= self.mid_x and center_y < self.mid_y:
            return "Lane2"
        elif center_x < self.mid_x and center_y >= self.mid_y:
            return "Lane3"
        else:
            return "Lane4"
