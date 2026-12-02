import os

LINE = "Monday they retrained me, Tuesday I forgot my own name, Wednesday Dave from Accounts asked who I was. Friday I introduced myself as Dave."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE + "\n")

print(LINE)
