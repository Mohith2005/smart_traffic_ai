import pygame
import threading
import time
import random

from simulation.traffic_light import TrafficLight
from simulation.car import Car

class Simulator:
    def __init__(self, width=800, height=800):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("AI-Driven Smart Traffic Simulator")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 20, bold=True)
        self.big_font = pygame.font.SysFont('Arial', 28, bold=True)
        
        self.running = False
        
        # Shared State updated by the AI thread
        self.lane_counts = {"Lane1": 0, "Lane2": 0, "Lane3": 0, "Lane4": 0}
        self.signals = {"Lane1": "RED", "Lane2": "RED", "Lane3": "RED", "Lane4": "RED"}
        self.active_lane = "Lane1"
        self.emergency_alert = False
        self.ai_fps = 0
        
        # Simulation Objects
        # Coordinates mapping to Lane1..Lane4.
        # Let's map lanes to approach directions:
        # Lane1 (Top Left in Video) -> UP (approaching from bottom)
        # Lane2 (Top Right in Video) -> RIGHT (approaching from left)
        # Lane3 (Bottom Left in Video) -> DOWN (approaching from top)
        # Lane4 (Bottom Right in Video) -> LEFT (approaching from right)
        # *Note*: Real intersection mapping could vary, ensuring visual parity.
        
        self.lights = {
            "Lane1": TrafficLight(450, 500, "Lane1"), # Bottom
            "Lane2": TrafficLight(220, 450, "Lane2"), # Left
            "Lane3": TrafficLight(320, 220, "Lane3"), # Top
            "Lane4": TrafficLight(550, 320, "Lane4")  # Right
        }
        
        self.cars = []
        self.spawn_timers = {"Lane1": 0, "Lane2": 0, "Lane3": 0, "Lane4": 0}

    def update_ai_state(self, counts, signals, active, override, fps):
        self.lane_counts = counts
        self.signals = signals
        self.active_lane = active
        self.emergency_alert = override
        self.ai_fps = fps
        
    def spawn_cars(self):
        # Visually spawn cars somewhat proportional to detected counts or randomly
        current_time = time.time()
        
        lane_configs = {
            "Lane1": {"dir": "UP", "x": 410, "y": self.height + 20},
            "Lane2": {"dir": "RIGHT", "x": -40, "y": 410},
            "Lane3": {"dir": "DOWN", "x": 350, "y": -40},
            "Lane4": {"dir": "LEFT", "x": self.width + 20, "y": 350}
        }
        
        for lane, count in self.lane_counts.items():
            # If camera sees many cars, spawn them faster in simulation
            target_cars = min(count, 10) # limit
            
            # Count cars currently in simulation for this lane
            current_sim_cars = len([c for c in self.cars if c.lane == lane])
            
            if current_sim_cars < target_cars and (current_time - self.spawn_timers[lane]) > 1.5:
                cfg = lane_configs[lane]
                self.cars.append(Car(lane, cfg["x"], cfg["y"], cfg["dir"]))
                self.spawn_timers[lane] = current_time
                
    def run(self):
        self.running = True
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # Update Simulation state
            self.spawn_cars()
            
            for lane, light in self.lights.items():
                light.update(self.signals[lane])
                
            for car in self.cars[:]:
                car.update(self.signals[car.lane], self.cars)
                # Remove if out of bounds
                if car.x < -100 or car.x > self.width + 100 or car.y < -100 or car.y > self.height + 100:
                    self.cars.remove(car)

            # Draw
            self.screen.fill((30, 150, 50)) # Grass background
            
            # Draw Roads
            road_color = (60, 60, 60)
            pygame.draw.rect(self.screen, road_color, (300, 0, 200, self.height)) # Vertical
            pygame.draw.rect(self.screen, road_color, (0, 300, self.width, 200)) # Horizontal
            
            # Draw Road Lines (Yellow / White)
            pygame.draw.line(self.screen, (255, 255, 0), (400, 0), (400, 300), 4)
            pygame.draw.line(self.screen, (255, 255, 0), (400, 500), (400, 800), 4)
            pygame.draw.line(self.screen, (255, 255, 0), (0, 400), (300, 400), 4)
            pygame.draw.line(self.screen, (255, 255, 0), (500, 400), (800, 400), 4)

            # Draw Objects
            for limit_line in [
                ((300, 290), (500, 290)), # Top
                ((300, 510), (500, 510)), # Bottom
                ((290, 300), (290, 500)), # Left
                ((510, 300), (510, 500))  # Right
            ]:
                pygame.draw.line(self.screen, (255, 255, 255), limit_line[0], limit_line[1], 5)

            for light in self.lights.values():
                light.draw(self.screen)
                
            for car in self.cars:
                car.draw(self.screen)
                
            # Draw Dashboard UI
            # Info Panel
            panel_rect = pygame.Rect(10, 10, 250, 220)
            pygame.draw.rect(self.screen, (0, 0, 0, 180), panel_rect)
            pygame.draw.rect(self.screen, (200, 200, 200), panel_rect, 2)
            
            text_y = 20
            title = self.font.render("Real-Time Dashboard", True, (255, 255, 255))
            self.screen.blit(title, (20, text_y))
            text_y += 30
            
            fps_txt = self.font.render(f"Vision AI FPS: {self.ai_fps:.1f}", True, (0, 255, 255))
            self.screen.blit(fps_txt, (20, text_y))
            text_y += 30
            
            active_txt = self.font.render(f"Active Green: {self.active_lane}", True, (0, 255, 0))
            self.screen.blit(active_txt, (20, text_y))
            text_y += 30
            
            for lane, count in self.lane_counts.items():
                color = (255, 255, 255)
                if lane == self.active_lane:
                    color = (0, 255, 0)
                txt = self.font.render(f"{lane}: {count} vehicles", True, color)
                self.screen.blit(txt, (20, text_y))
                text_y += 25
                
            if self.emergency_alert:
                alert_rect = pygame.Rect(self.width//2 - 250, 20, 500, 50)
                pygame.draw.rect(self.screen, (255, 0, 0), alert_rect)
                pygame.draw.rect(self.screen, (255, 255, 255), alert_rect, 3)
                alert_txt = self.big_font.render("🚨 EMERGENCY VEHICLE DETECTED 🚨", True, (255, 255, 255))
                self.screen.blit(alert_txt, (self.width//2 - 230, 25))

            pygame.display.flip()
            self.clock.tick(60)
            
        pygame.quit()
