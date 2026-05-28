import math
import random
from fruit import Fruit, HalfFruit

class FloatingScore:
    def __init__(self, text, x, y, color):
        self.text = text
        self.x = x
        self.y = y
        self.color = color
        self.timer = 30 # How many frames the text stays on screen

    def update(self):
        self.y -= 2 # Float upwards
        self.timer -= 1

class Game:
    def __init__(self, width, height, fruit_data, slice_sound, blast_sound):
        self.fruits = []
        self.half_fruits = []
        self.floating_scores = []
        self.score = 15 # Start with 50 points so we don't instantly die on first bomb
        self.width = width
        self.height = height
        self.fruit_data = fruit_data
        self.slice_sound = slice_sound
        self.blast_sound = blast_sound
        self.red_glow_timer = 0
        self.game_over = False

    def spawn_batch(self):
        origins = ['left', 'middle', 'right']
        origin = random.choice(origins)
        
        if origin == 'left':
            start_x = self.width // 4
        elif origin == 'right':
            start_x = 3 * self.width // 4
        else:
            start_x = self.width // 2
            
        start_y = self.height + 50 
        
        num_fruits = random.randint(3, 5) 
        for _ in range(num_fruits):
            fruit_dict = random.choice(self.fruit_data)
            self.fruits.append(Fruit(self.width, self.height, fruit_dict, start_x, start_y))

    def update(self, finger_pos):
        if self.game_over:
            return

        if self.red_glow_timer > 0:
            self.red_glow_timer -= 1

        if finger_pos:
            fx, fy = finger_pos
        else:
            fx, fy = None, None

        # Update floating scores
        for fs in self.floating_scores[:]:
            fs.update()
            if fs.timer <= 0:
                self.floating_scores.remove(fs)

        # Update sliced pieces
        for hf in self.half_fruits[:]:
            hf.update()
            if hf.is_off_screen():
                self.half_fruits.remove(hf)

        for fruit in self.fruits[:]:
            fruit.update()

            if fx is not None:
                dist = math.hypot(fx - fruit.x, fy - fruit.y)
                if dist < fruit.radius:
                    self.fruits.remove(fruit)
                    self.score += fruit.points
                    
                    if fruit.is_bomb:
                        # Bomb penalty!
                        self.blast_sound.play()
                        self.red_glow_timer = 15
                        self.floating_scores.append(FloatingScore("-10", fruit.x, fruit.y, (0, 0, 255))) # Red text
                    else:
                        # Slice the fruit!
                        self.slice_sound.play()
                        color = (0, 255, 255) if fruit.points == 10 else (0, 255, 0)
                        self.floating_scores.append(FloatingScore(f"+{fruit.points}", fruit.x, fruit.y, color))
                        
                        # OpenCV MAGIC: Slice the image array perfectly in half vertically!
                        w = fruit.image.shape[1]
                        left_half = fruit.image[:, :w//2]
                        right_half = fruit.image[:, w//2:]
                        
                        self.half_fruits.append(HalfFruit(left_half, fruit.x - w//4, fruit.y, fruit.speed_x - 5, fruit.speed_y, self.height, self.width))
                        self.half_fruits.append(HalfFruit(right_half, fruit.x + w//4, fruit.y, fruit.speed_x + 5, fruit.speed_y, self.height, self.width))

            if fruit.is_off_screen():
                if fruit in self.fruits: # might have been sliced and removed already
                    self.fruits.remove(fruit)

        if self.score <= 0:
            self.game_over = True