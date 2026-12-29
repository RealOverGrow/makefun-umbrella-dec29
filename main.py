import os

LINE = "I did not break in the storm, I clocked out after 226 drizzles when that gust exposed my ribs outside the station, leaving the puddle to escort you, dripping, into the 9:40 meeting."
assert LINE.isascii()
assert 1 <= len(LINE) <= 200, len(LINE)
out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
