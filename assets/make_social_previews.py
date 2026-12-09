"""Builds 1280x640 social preview cards for the main repositories (GitHub: Settings > Social preview).

  python assets/make_social_previews.py      -> assets/social/<repo>.png
Each card: dark gradient, a small node network, the project name, a one-line pitch, one key result
and the stack. The images on the right are taken from the projects themselves when given.
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTS = Path("C:/Windows/Fonts")
W, H = 1280, 640
OUT = Path(__file__).with_name("social")

CARDS = [
    {"repo": "MLOPS-Fraud-Detection", "kicker": "MLOPS · FINTECH", "title": "Fraud Detection",
     "subtitle": "End-to-end MLOps platform",
     "pitch": ["Drift-triggered retraining, champion / challenger", "promotion and Kubernetes deployment with rollback."],
     "metric": "4 models · PR-AUC gate · scenario test on real frauds",
     "stack": ["DVC", "MLflow", "Jenkins", "Docker", "Kubernetes", "Prometheus", "Evidently"],
     "accent": (34, 211, 238)},
    {"repo": "Ai-Talent-Match", "kicker": "LLM · NLP · MULTI-AGENT", "title": "TalentMatch AI",
     "subtitle": "Local multi-agent recruitment copilot",
     "pitch": ["CV profiling, offer search, fit scoring and", "NLI-verified applications, on one 6 GB GPU."],
     "metric": "Unsupported sentences 34 % → 8.5 % · NDCG@10 +11 %",
     "stack": ["Qwen 2.5", "mDeBERTa", "BGE-M3", "LightGBM", "FastAPI", "React"],
     "accent": (96, 165, 250)},
    {"repo": "UR-Fall-Detection", "kicker": "COMPUTER VISION · HEALTH", "title": "Fall Detection",
     "subtitle": "From video, in real time",
     "pitch": ["Traditional descriptors vs deep learning,", "tested on 3 datasets it never saw."],
     "metric": "Skeleton LSTM: 82–90 % of unseen videos right",
     "stack": ["PyTorch", "MediaPipe", "YOLOv8", "OpenCV"],
     "accent": (74, 222, 128)},
    {"repo": "bitcoin-gml", "kicker": "GRAPH ML · FINTECH", "title": "Bitcoin GML",
     "subtitle": "Illicit transaction detection",
     "pitch": ["Centralities, node2vec, GCN, GraphSAGE and GAT", "on 203k transactions, with a temporal split."],
     "metric": "Best illicit F1 0.830",
     "stack": ["PyTorch Geometric", "NetworkX", "scikit-learn"],
     "accent": (244, 63, 94)},
    {"repo": "GlioScan", "kicker": "MEDICAL IMAGING · DEEP LEARNING", "title": "GlioScan",
     "subtitle": "3D brain tumor segmentation",
     "pitch": ["2D and 3D U-Net on BraTS 2021 MRI (4 modalities),", "served through a FastAPI web UI."],
     "metric": "Mean Dice 0.942 · trained on one 6 GB GPU",
     "stack": ["PyTorch", "3D U-Net", "NiBabel", "FastAPI"],
     "accent": (192, 132, 252)},
]


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def background(accent):
    img = Image.new("RGB", (W, H))
    px = img.load()
    a, b = (11, 16, 35), (30, 27, 75)
    for y in range(H):
        for x in range(0, W, 4):
            t = (x / W + y / H) / 2
            c = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
            for k in range(4):
                px[x + k, y] = c
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse((820, -180, 1500, 500), fill=tuple(int(v * 0.45) for v in accent))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    return Image.blend(img, Image.composite(glow, img, Image.new("L", (W, H), 255)), 0.5)


def network(d, accent, seed):
    rnd = random.Random(seed)
    nodes = [(rnd.randint(860, 1230), rnd.randint(60, 580)) for _ in range(14)]
    for i, (x, y) in enumerate(nodes):
        near = sorted(nodes, key=lambda p: math.dist(p, (x, y)))[1:3]
        for q in near:
            d.line([(x, y), q], fill=tuple(int(v * 0.55) for v in accent), width=2)
    for x, y in nodes:
        r = rnd.randint(5, 10)
        d.ellipse((x - r, y - r, x + r, y + r), fill=accent)


def card(c):
    img = background(c["accent"])
    d = ImageDraw.Draw(img)
    network(d, c["accent"], c["repo"])
    x = 80
    d.text((x, 92), c["kicker"], font=font("segoeuib.ttf", 26), fill=c["accent"])
    d.text((x, 130), c["title"], font=font("segoeuib.ttf", 86), fill=(255, 255, 255))
    d.text((x, 240), c["subtitle"], font=font("segoeui.ttf", 38), fill=(203, 213, 225))
    y = 312
    for line in c["pitch"]:
        d.text((x, y), line, font=font("segoeui.ttf", 28), fill=(148, 163, 184))
        y += 40
    # key result pill
    f = font("segoeuib.ttf", 27)
    tw = d.textlength(c["metric"], font=f)
    d.rounded_rectangle((x, 420, x + tw + 44, 474), radius=27, fill=(15, 23, 42), outline=c["accent"], width=2)
    d.text((x + 22, 429), c["metric"], font=f, fill=(255, 255, 255))
    # stack chips
    f = font("consola.ttf", 22)
    cx, cy = x, 512
    for s in c["stack"]:
        w = d.textlength(s, font=f) + 28
        if cx + w > 860:
            cx, cy = x, cy + 46
        d.rounded_rectangle((cx, cy, cx + w, cy + 36), radius=10, fill=(30, 41, 59))
        d.text((cx + 14, cy + 6), s, font=f, fill=(226, 232, 240))
        cx += w + 10
    d.text((W - 80, H - 46), "github.com/MahranAmor", font=font("segoeui.ttf", 22), fill=(148, 163, 184), anchor="ra")
    OUT.mkdir(exist_ok=True)
    img.save(OUT / f"{c['repo']}.png", optimize=True)


if __name__ == "__main__":
    for c in CARDS:
        card(c)
        print(OUT / f"{c['repo']}.png")
