import random

class Fruit:
    def __init__(self, width, height, fruit_dict, start_x, start_y):
        self.x = start_x
        self.y = start_y
        self.image = fruit_dict['image']
        self.points = fruit_dict['points']
        self.is_bomb = fruit_dict['is_bomb']
        self.radius = self.image.shape[1] // 2 
        self.screen_height = height
        self.screen_width = width
        
        # Throw angle depends on where it spawns!
        if start_x < width // 3:
            self.speed_x = random.randint(3, 12)
        elif start_x > 2 * width // 3:
            self.speed_x = random.randint(-12, -3)
        else:
            self.speed_x = random.randint(-8, 8)
            
        self.speed_y = random.randint(-50, -25) # Huge negative Y speed (throws UP) --> anti-gravity throwing
        self.gravity = 1.5 # Constant downward acceleration (pulls it back down)

    def update(self):
        # Apply speeds to position
        self.x += int(self.speed_x)
        self.y += int(self.speed_y)
        
        # Apply gravity to Y speed
        self.speed_y += self.gravity

    def is_off_screen(self):
        # The fruit is off screen if it falls completely below the bottom
        return self.y > self.screen_height + 150 or self.x < -150 or self.x > self.screen_width + 150

class HalfFruit:
    def __init__(self, image, x, y, speed_x, speed_y, screen_height, screen_width):
        self.x = x
        self.y = y
        self.image = image
        self.speed_x = speed_x
        self.speed_y = speed_y
        self.gravity = 1.5
        self.screen_height = screen_height
        self.screen_width = screen_width

    def update(self):
        self.x += int(self.speed_x)
        self.y += int(self.speed_y)
        self.speed_y += self.gravity

    def is_off_screen(self):
        return self.y > self.screen_height + 150 or self.x < -150 or self.x > self.screen_width + 150