import numpy as np

"""
Challenge B: An image as an array
Run np.random.seed(2) and create a 100x100 uint8 grayscale image.
Flip, crop centre 40x40, brighten with and without clip, and threshold.
"""
np.random.seed(2)
img = np.random.randint(0, 256, (100, 100)).astype(np.uint8)

# (a) flip horizontally and vertically
flip_h = img[:, ::-1]
flip_v = img[::-1, :]
print("Flipped shapes:", flip_h.shape, flip_v.shape)

# (b) crop centre 40x40
crop = img[30:70, 30:70]
print("Cropped shape:", crop.shape)

# (c) brighten by adding 20
overflow_img = img + np.uint8(20)
darker_count = np.sum(overflow_img < img)
print("Pixels that became darker due to uint8 overflow:", darker_count)
# Explanation: uint8 holds values 0-255; adding 20 to values >= 236 wraps around modulo 256 (e.g., 250 + 20 -> 14).

bright_img = np.clip(img.astype(np.int16) + 20, 0, 255).astype(np.uint8)
print("Clipped max pixel:", bright_img.max())

# (d) threshold above 128 -> 255, else 0
thresh = np.where(img > 128, 255, 0).astype(np.uint8)
white_pixels = np.sum(thresh == 255)
print("White pixels:", white_pixels)
