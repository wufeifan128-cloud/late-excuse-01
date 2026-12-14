"""Funniest One-Line Late Excuse 参赛入口。"""
from pathlib import Path

LINE = (
    "Sorry I'm late — my GPS said 'recalculating' so many times I assumed "
    "it was having a crisis and stayed to support it emotionally."
)


# 修订：把 GPS 拟人成情绪危机，落点更具体。
def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
