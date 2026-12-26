import os

sentence = "Every morning I tell myself I'll only hit snooze once, then I press it three times and stand barefoot on the cold bathroom tile pretending the shower will feel warm by the time I finally get in."

assert len(sentence) <= 240, len(sentence)

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(sentence)
    # no trailing newline
    f.flush()
    os.fsync(f.fileno())
print(len(sentence))
