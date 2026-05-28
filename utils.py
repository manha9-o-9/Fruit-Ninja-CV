import cv2
import numpy as np

def overlay_transparent(background, overlay, x, y):
    """
    Overlays a transparent PNG onto the background frame at center (x, y).
    """
    h, w = overlay.shape[:2]
    
    # Top-left corner based on center x, y
    start_y, start_x = y - h // 2, x - w // 2
    
    # Calculate bounds for slicing the background and overlay
    y1, y2 = max(0, start_y), min(background.shape[0], start_y + h)
    x1, x2 = max(0, start_x), min(background.shape[1], start_x + w)
    
    # If completely out of bounds, do nothing
    if y1 >= y2 or x1 >= x2:
        return
        
    # Corresponding bounds in the overlay image
    y1o, y2o = y1 - start_y, y2 - start_y
    x1o, x2o = x1 - start_x, x2 - start_x
    
    # Extract slices
    overlay_slice = overlay[y1o:y2o, x1o:x2o]
    bg_slice = background[y1:y2, x1:x2]
    
    # Perform alpha blending
    alpha = overlay_slice[:, :, 3] / 255.0
    alpha = np.expand_dims(alpha, axis=2)
    
    # Replace the background slice with the blended pixels
    bg_slice[:] = alpha * overlay_slice[:, :, :3] + (1 - alpha) * bg_slice
