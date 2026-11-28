#!/usr/bin/env python3
"""產生 index.html：把小小畫家（../coloring/index.html）的圖案定義複製進拼圖遊戲。

小小畫家的圖改了（例如加新動物），重跑這支就會同步：
    python3 build/build.py
"""
from pathlib import Path

here = Path(__file__).resolve().parent
painter = (here / "../../coloring/index.html").resolve().read_text(encoding="utf-8")
start = painter.index("/* ===== 顏料 ===== */")
end = painter.index("/* ===== 存檔 ===== */")
art = painter[start:end].rstrip()
src = (here / "src.html").read_text(encoding="utf-8")
assert src.count("/*ART*/") == 1
out = src.replace("/*ART*/", art)
(here.parent / "index.html").write_text(out, encoding="utf-8")
print(f"index.html 已產生（{len(out)} 字元，圖案 {art.count('id: ')} 張）")
