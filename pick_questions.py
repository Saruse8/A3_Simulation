"""Pick 7 interview questions: 2 basic, 3 intermediate, 2 advanced.
Questions already used in saved interviews are avoided while enough others remain."""
import glob
import random
import re
from pathlib import Path

ROOT = Path(__file__).parent
PLAN = [("basic", 2), ("intermediate", 3), ("advanced", 2)]

bank = (ROOT / "question-bank.md").read_text(encoding="utf-8")
questions = re.findall(r"^## (Q\d+) · (\w+) · sources: ([\d,]+)", bank, re.M)

used = set()
for path in glob.glob(str(ROOT / "interviews" / "*.md")):
    line = re.search(r"^Questions:.*$", Path(path).read_text(encoding="utf-8"), re.M)
    if line:
        used.update(re.findall(r"Q\d+", line.group()))

picked, topics = [], set()
for level, count in PLAN:
    pool = [q for q in questions if q[1] == level]
    random.shuffle(pool)
    pool.sort(key=lambda q: q[0] in used)  # unused first
    chosen = []
    for qid, _, sources in pool:
        if len(chosen) < count and not topics & set(sources.split(",")):
            chosen.append(qid)
            topics.update(sources.split(","))
    chosen += [q[0] for q in pool if q[0] not in chosen][: count - len(chosen)]
    picked += chosen

print(" ".join(picked))
