from __future__ import annotations
import math, random
from PIL import Image, ImageDraw

CANVAS = 128

def blank() -> Image.Image:
    return Image.new("L", (CANVAS, CANVAS), 255)

def _rand_center(margin: int = 18) -> tuple[int,int]:
    return (
        random.randint(margin, CANVAS - margin),
        random.randint(margin, CANVAS - margin),
    )

def draw_circle(img: Image.Image, radius: int, center=None) -> None:
    d = ImageDraw.Draw(img)
    cx, cy = center or _rand_center()
    bbox = [cx-radius, cy-radius, cx+radius, cy+radius]
    d.ellipse(bbox, fill=0)

def draw_square(img: Image.Image, size: int, center=None) -> None:
    d = ImageDraw.Draw(img)
    cx, cy = center or _rand_center()
    half = size // 2
    d.rectangle([cx-half, cy-half, cx+half, cy+half], fill=0)

def draw_triangle(img: Image.Image, size: int, center=None, angle_deg: int = 0) -> None:
    d = ImageDraw.Draw(img)
    cx, cy = center or _rand_center()
    h = int(size * math.sqrt(3) / 2)
    pts = [(cx, cy - 2*h//3), (cx - size//2, cy + h//3), (cx + size//2, cy + h//3)]

    theta = math.radians(angle_deg % 360)
    rot = []
    for x,y in pts:
        dx, dy = x - cx, y - cy
        rx = cx + dx*math.cos(theta) - dy*math.sin(theta)
        ry = cy + dx*math.sin(theta) + dy*math.cos(theta)
        rot.append((rx, ry))
    d.polygon(rot, fill=0)

def random_shape(img: Image.Image) -> None:
    shape = random.choice(["circle", "square", "triangle"])
    if shape == "circle":
        draw_circle(img, radius=random.randint(10, 22))
    elif shape == "square":
        draw_square(img, size=random.randint(18, 34))
    else:
        draw_triangle(img, size=random.randint(22, 40), angle_deg=random.choice([0, 30, 60, 90, 120]))
