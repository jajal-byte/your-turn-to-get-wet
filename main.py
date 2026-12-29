import os

SENTENCE = "After ten years of you shaking me dry over strangers on the train, I decided today you could get wet too."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(SENTENCE)
