import cv2
import os
import random
import pygame # Used strictly for playing audio
from hand_tracker import HandTracker
from game import Game
from utils import overlay_transparent

# Initialize the audio system
pygame.mixer.init()
slice_sound = pygame.mixer.Sound("slice.mp3")
blast_sound = pygame.mixer.Sound("blast.wav")

FRUIT_SIZE = (120, 120) 

image_folder = "fruit_images"
image_names = [os.path.join(image_folder, f) for f in os.listdir(image_folder) if f.endswith('.png')]

fruit_data = []

for name in image_names:
    # Skip the bomb in this regular loop so we can handle it specifically
    if "bomb" in name.lower():
        continue
        
    img = cv2.imread(name, cv2.IMREAD_UNCHANGED)
    
    if img is not None:
        resized_img = cv2.resize(img, FRUIT_SIZE)
        
        basename = os.path.basename(name).lower()
        if basename in ['lemon.png', 'kiwi.png', 'watermelon.png']:
            points = 8
        else:
            points = 4
            
        fruit_data.append({'image': resized_img, 'points': points, 'is_bomb': False})
    else:
        print(f"Warning: Could not find image '{name}'.")

# Explicitly load the bomb image if it exists
bomb_path = os.path.join(image_folder, "bomb.png")
if os.path.exists(bomb_path):
    bomb_img = cv2.imread(bomb_path, cv2.IMREAD_UNCHANGED)
    if bomb_img is not None:
        resized_bomb = cv2.resize(bomb_img, FRUIT_SIZE)
        fruit_data.append({'image': resized_bomb, 'points': -10, 'is_bomb': True})

cap = cv2.VideoCapture(0)
# Request a higher resolution (1280x720 HD or 1920x1080 Full HD). 
# The camera will pick the closest supported resolution.
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

tracker = HandTracker()

ret, frame = cap.read()
h, w, _ = frame.shape

game = Game(w, h, fruit_data, slice_sound, blast_sound)

blade_trail = []

cv2.namedWindow("Game", cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO) # game is the window id
cv2.setWindowProperty("Game", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    finger = tracker.get_finger_pos(frame)
    
    if finger:
        blade_trail.append(finger)
        if len(blade_trail) > 12:  # Keep last 12 points for the trail
            blade_trail.pop(0)
    else:
        # Gradually reduce trail if hand is lost for smooth fading
        if len(blade_trail) > 0:
            blade_trail.pop(0)

    # Gravity batched spawner: wait until screen is clear, then throw!
    if len(game.fruits) == 0:
        game.spawn_batch()

    game.update(finger)

    # If the game is over, freeze and show text
    if game.game_over:
        cv2.putText(frame, "GAME OVER!", (w//2 - 250, h//2), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 10)
        cv2.putText(frame, "Press ESC to exit", (w//2 - 150, h//2 + 80), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    else:
        # Draw red glow if bomb hit
        if game.red_glow_timer > 0:
            overlay = frame.copy()
            overlay[:] = (0, 0, 255) # Red wash
            alpha = game.red_glow_timer / 15.0 # Fade out
            cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

        # draw fruits 
        for fruit in game.fruits:
            overlay_transparent(frame, fruit.image, fruit.x, fruit.y)
            
        # draw sliced half fruits
        for hf in game.half_fruits:
            overlay_transparent(frame, hf.image, hf.x, hf.y)

        # draw floating scores
        for fs in game.floating_scores:
            cv2.putText(frame, fs.text, (fs.x, fs.y), cv2.FONT_HERSHEY_SIMPLEX, 1.5, fs.color, 3)

    # draw blade outer glow
    for i in range(1, len(blade_trail)):
        thickness = int(2 + (i / len(blade_trail)) * 15)
        cv2.line(frame, blade_trail[i - 1], blade_trail[i], (255, 200, 100), thickness, cv2.LINE_AA)
        cv2.circle(frame, blade_trail[i], thickness // 2, (255, 200, 100), -1, cv2.LINE_AA)
        if i == 1:
            cv2.circle(frame, blade_trail[i - 1], thickness // 2, (255, 200, 100), -1, cv2.LINE_AA)

    # draw blade inner core
    for i in range(1, len(blade_trail)):
        thickness = int(1 + (i / len(blade_trail)) * 6)
        cv2.line(frame, blade_trail[i - 1], blade_trail[i], (255, 255, 255), thickness, cv2.LINE_AA)
        cv2.circle(frame, blade_trail[i], thickness // 2, (255, 255, 255), -1, cv2.LINE_AA)
        if i == 1:
            cv2.circle(frame, blade_trail[i - 1], thickness // 2, (255, 255, 255), -1, cv2.LINE_AA)

    # score
    cv2.putText(frame, f"Score: {game.score}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Game", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break
