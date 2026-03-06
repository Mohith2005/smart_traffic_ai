import pygame

class TrafficLight:
    def __init__(self, x, y, lane_name):
        self.x = x
        self.y = y
        self.lane_name = lane_name
        self.state = "RED"
        
        # Dimensions
        self.width = 30
        self.height = 90
        self.radius = 10
        
        # Colors
        self.colors = {
            "RED": (255, 0, 0),
            "YELLOW": (255, 255, 0),
            "GREEN": (0, 255, 0),
            "OFF_RED": (100, 0, 0),
            "OFF_YELLOW": (100, 100, 0),
            "OFF_GREEN": (0, 100, 0),
            "BOX": (50, 50, 50)
        }

    def update(self, state):
        self.state = state

    def draw(self, screen):
        # Draw box
        pygame.draw.rect(screen, self.colors["BOX"], (self.x, self.y, self.width, self.height), border_radius=5)
        
        # Draw lights
        r_color = self.colors["RED"] if self.state == "RED" else self.colors["OFF_RED"]
        y_color = self.colors["YELLOW"] if self.state == "YELLOW" else self.colors["OFF_YELLOW"]
        g_color = self.colors["GREEN"] if self.state == "GREEN" else self.colors["OFF_GREEN"]
        
        center_x = self.x + self.width // 2
        
        pygame.draw.circle(screen, r_color, (center_x, self.y + 20), self.radius)
        pygame.draw.circle(screen, y_color, (center_x, self.y + 45), self.radius)
        pygame.draw.circle(screen, g_color, (center_x, self.y + 70), self.radius)
