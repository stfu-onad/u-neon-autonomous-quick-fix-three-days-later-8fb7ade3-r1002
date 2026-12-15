import os

LINE = (
    "Update: the five-minute quick fix is done! Three days, one full rewrite, "
    "but I renamed the bug 'legacy architecture,' so it looks intentional now."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
