import pygame
import random

class Car:
    def __init__(self, lane, x, y, direction):
        self.lane = lane
        self.x = x
        self.y = y
        self.direction = direction  # 'UP', 'DOWN', 'LEFT', 'RIGHT'
        
        # Dimensions and visuals
        self.width = 20 if direction in ['UP', 'DOWN'] else 40
        self.height = 40 if direction in ['UP', 'DOWN'] else 20
        self.color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
        
        self.speed = random.uniform(2, 4)
        self.state = "MOVING" # Can be MOVING or STOPPED
        
        # Intersection bounds where cars must wait if RED
        # Assuming an 800x800 window, intersection is approx 300-500
        self.stop_lines = {
            "UP": 520,   # approaching from bottom
            "DOWN": 250, # approaching from top
            "LEFT": 520, # approaching from right
            "RIGHT": 250 # approaching from left
        }

    def update(self, signal_state, all_cars):
        # 1. Determine if at stop line and light is RED/YELLOW
        at_intersection = False
        
        if self.direction == "UP" and self.y > self.stop_lines["UP"] and (self.y - self.speed) <= self.stop_lines["UP"]:
            at_intersection = True
        elif self.direction == "DOWN" and self.y < self.stop_lines["DOWN"] and (self.y + self.speed + self.height) >= self.stop_lines["DOWN"]:
            at_intersection = True
        elif self.direction == "LEFT" and self.x > self.stop_lines["LEFT"] and (self.x - self.speed) <= self.stop_lines["LEFT"]:
            at_intersection = True
        elif self.direction == "RIGHT" and self.x < self.stop_lines["RIGHT"] and (self.x + self.speed + self.width) >= self.stop_lines["RIGHT"]:
            at_intersection = True

        if at_intersection and signal_state != "GREEN":
            self.state = "STOPPED"
        elif signal_state == "GREEN" and self.state == "STOPPED":
             self.state = "MOVING"
             
        # Collision prevention (stop if car ahead is stopped)
        for other in all_cars:
            if other != self and other.lane == self.lane:
                dist = 0
                if self.direction == "UP" and self.y > other.y:
                    dist = self.y - (other.y + other.height)
                    if 0 < dist < 10: self.state = "STOPPED"
                elif self.direction == "DOWN" and self.y < other.y:
                    dist = other.y - (self.y + self.height)
                    if 0 < dist < 10: self.state = "STOPPED"
                elif self.direction == "LEFT" and self.x > other.x:
                    dist = self.x - (other.x + other.width)
                    if 0 < dist < 10: self.state = "STOPPED"
                elif self.direction == "RIGHT" and self.x < other.x:
                    dist = other.x - (self.x + self.width)
                    if 0 < dist < 10: self.state = "STOPPED"

        # 2. Move
        if self.state == "MOVING":
            if self.direction == "UP": self.y -= self.speed
            elif self.direction == "DOWN": self.y += self.speed
            elif self.direction == "LEFT": self.x -= self.speed
            elif self.direction == "RIGHT": self.x += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height), border_radius=4)
