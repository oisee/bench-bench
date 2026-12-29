#!/usr/bin/env python3
"""Draw the README charts from data/*.csv into docs/img/ (standard library only).

    bin/readme-charts.py            -> docs/img/<chart>-light.svg and -dark.svg

Every number comes from data/runs.csv, data/leaderboard.csv, data/smoke4-local.csv or data/local-december.csv.
"""
import csv, os
from html import escape

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(B, "docs", "img")
W = 860
FONT = "system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
MODES = {
    "light": dict(bg="#ffffff", ink="#191919", dim="#666666", grid="#e6e6e6", a="#257de0", b="#f47230",
                  good="#0aac23", bad="#dc3c3d", stop="#8a8a8a", none="#cfcfcf"),
    "dark": dict(bg="#191919", ink="#efefef", dim="#9c9c9c", grid="#333333", a="#338ced", b="#e76624",
                 good="#0aac23", bad="#dc3c3d", stop="#7d7d7d", none="#4a4a4a"),
}
TASKS = ["L1a-osg678", "L1b-osg680", "L2a-osg693", "L2b-abapiti87", "L3a-minz39", "L3b-abapiti95"]
CLOUD = [("ant-opus-claude", "Opus · Claude Code"), ("zai-glm53-claude", "GLM-5.3 · Claude Code"),
         ("az-sol61-codex", "Sol 6.1 medium · Codex"), ("oai-luna-codex-x", "Luna xhigh · Codex"),
         ("zai-glm53-pi", "GLM-5.3 · Pi"), ("zai-glm53-codex", "GLM-5.3 · Codex"),
         ("oai-luna-codex-m", "Luna medium · Codex"), ("oai-luna-codex-h", "Luna high · Codex"),
         ("ali-qwen37-pi", "Qwen 3.7 Plus · Pi"), ("ali-glm5-pi", "GLM-5 · Pi"),
         ("ali-kimi25-pi", "Kimi K2.5 · Pi"), ("ali-minimax25-pi", "MiniMax M2.5 · Pi")]
LOCAL = [("custom-qwen38fn-claude", "Qwen3.8-Flash-Next · vLLM, 96 GB"), ("custom-swift15-i7-claude", "Swift 1.5 · Strata"),
         ("custom-qwen4-i7-claude", "Qwen4-35B-A3B · Strata"), ("custom-swift-qwen4-i7-claude", "Swift-Qwen4-35B-A3B · Strata"),
         ("custom-qwen38fn-k192pimp16-i7-claude", "Qwen3.8-FN K192p-implant16 · llama.cpp"),
         ("custom-qwen38fn-k224-i7-claude", "Qwen3.8-FN DSLab K224 · llama.cpp"),
         ("custom-glimmer15-i7-claude", "Muse Glimmer 1.5 30B · llama.cpp"), ("custom-m5nano-strata-claude", "Mistral 5 Nano Compact · Strata"),
         ("custom-cascade3-mi50-claude", "Cascade 3 30B-A3B · llama.cpp, MI50"),
         ("custom-venus35-mi50-claude", "Agent-Venus-35BA3B · llama.cpp, MI50")]


def rows(name):
    with open(os.path.join(B, "data", name), newline="") as f:
        return list(csv.DictReader(f))


def first_runs():
    """First run per executor and task: a repeat never replaces it."""
    out = {}
    for r in sorted(rows("runs.csv"), key=lambda r: (int(r["round"]), r["started_at"])):
        out.setdefault((r["executor"], r["task"]), r)
    return out


class Svg:
    def __init__(self, c, h, title, desc):
        self.c, self.h, self.o = c, h, []
        self.title, self.desc = title, desc

    def text(self, x, y, s, size=13, fill="ink", anchor="start", weight=400):
        self.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{self.c[fill]}" '
                      f'text-anchor="{anchor}" font-weight="{weight}" stroke="{self.c["bg"]}" stroke-width="4" '
                      f'stroke-linejoin="round" paint-order="stroke">{escape(s)}</text>')

    def head(self, title, sub):
        self.text(20, 32, title, 18, weight=600)
        for i, s in enumerate(sub):
            self.text(20, 54 + 18 * i, s, 13, "dim")

    def line(self, x1, y1, x2, y2, color="grid", w=1):
        self.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{self.c[color]}" stroke-width="{w}"/>')

    def bar(self, x, y, w, h, color):
        r = min(4, w / 2)
        self.o.append(f'<path d="M{x:.1f} {y:.1f}h{w - r:.1f}a{r} {r} 0 0 1 {r} {r}v{h - 2 * r:.1f}a{r} {r} 0 0 1 -{r} {r}h-{w - r:.1f}z" '
                      f'fill="{self.c[color]}"/>')

    def swatch(self, x, y, color, label):
        self.o.append(f'<rect x="{x}" y="{y - 10}" width="12" height="12" rx="3" fill="{self.c[color]}"/>')
        self.text(x + 18, y, label, 12, "dim")

    def mark(self, cx, cy, kind):
        if kind == "none":
            return self.line(cx - 5, cy, cx + 5, cy, "none", 2)
        self.o.append(f'<rect x="{cx - 21}" y="{cy - 10}" width="42" height="20" rx="4" fill="{self.c[kind]}"/>')
        p = {"good": f"M{cx - 5} {cy}l4 4l7 -8", "bad": f"M{cx - 4} {cy - 4}l8 8m0 -8l-8 8",
             "stop": f"M{cx - 3} {cy - 4}v8m6 -8v8"}[kind]
        self.o.append(f'<path d="{p}" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')

    def save(self, name, mode):
        with open(os.path.join(OUT, f"{name}-{mode}.svg"), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {self.h}" width="{W}" height="{self.h}" '
                    f'font-family="{FONT}" role="img" aria-labelledby="t d"><title id="t">{escape(self.title)}</title>'
                    f'<desc id="d">{escape(self.desc)}</desc><rect width="{W}" height="{self.h}" rx="8" fill="{self.c["bg"]}"/>'
                    + "".join(self.o) + "</svg>\n")


def hm(s):
    m = round(s / 60)
    return f"{m} min" if m < 60 else f"{m // 60} h {m % 60:02d} min"


def solved_matrix(c, runs):
    kind = lambda r: "none" if r is None else "good" if r["effective_resolved"] == "True" else "stop" if r["stop"] == "OPERATOR" else "bad"
    groups = [("Cloud models", CLOUD), ("Local models, run at home", LOCAL)]
    s = Svg(c, 150 + 27 * (len(CLOUD) + len(LOCAL)) + 2 * 32, "Which tasks each agent solved",
            "; ".join(f"{n}: {sum(kind(runs.get((e, t))) == 'good' for t in TASKS)} solved" for _, g in groups for e, n in g))
    s.head("Which tasks each agent solved", ["Six real pull requests, easiest on the left. One run per cell, so one task of difference can be luck. Local rows name the engine."])
    x0, step = 330, 72
    s.mark(41, 82, "good"); s.text(70, 86, "solved", 12, "dim")
    s.mark(151, 82, "bad"); s.text(180, 86, "failed", 12, "dim")
    s.mark(257, 82, "stop"); s.text(286, 86, "stopped before its limit", 12, "dim")
    s.mark(446, 82, "none"); s.text(460, 86, "not run", 12, "dim")
    y = 124
    for i, t in enumerate(TASKS):
        s.text(x0 + i * step, y, t[:3], 13, "ink", "middle", 600)
    s.text(W - 24, y, "Solved", 13, "ink", "end", 600)
    y += 8
    for title, g in groups:
        y += 24
        s.text(20, y, title, 12, "dim", weight=600)
        y += 8
        for e, n in g:
            y += 27
            ks = [kind(runs.get((e, t))) for t in TASKS]
            s.text(20, y - 4, n)
            for i, k in enumerate(ks):
                s.mark(x0 + i * step, y - 9, k)
            s.text(W - 24, y - 4, f"{ks.count('good')} of {sum(k in ('good', 'bad') for k in ks)}", 13, "ink", "end", 600)
    return s


def hbars(c, title, sub, data, fmt, legend=None, ticks=None, tickfmt=str, x0=290, room=110):
    """data: (label, value, color key[, text after the value])"""
    top = 54 + 18 * len(sub) + (24 if legend else 4)
    s = Svg(c, top + 30 * len(data) + 40, title, "; ".join(f"{d[0]}: {fmt(d[1])}{d[3] if len(d) > 3 else ''}" for d in data))
    s.head(title, sub)
    if legend:
        x = 20
        for col, lab in legend:
            s.swatch(x, top - 12, col, lab); x += 40 + 7 * len(lab)
    span = W - x0 - room
    mx = max(max(d[1] for d in data), ticks[-1] if ticks else 0)
    bottom = top + 30 * len(data)
    for t in ticks or []:
        x = x0 + span * t / mx
        s.line(x, top, x, bottom); s.text(x, bottom + 18, tickfmt(t), 12, "dim", "middle")
    for i, (n, v, col, *more) in enumerate(data):
        y = top + 30 * i + 6
        s.text(x0 - 12, y + 14, n, 13, "ink", "end")
        s.bar(x0, y, max(span * v / mx, 3), 18, col)
        s.text(x0 + span * v / mx + 8, y + 14, fmt(v) + "".join(more), 13, "ink", weight=600)
    return s


def time_chart(c, runs):
    four = [t for t in TASKS if t[:3] in ("L1a", "L1b", "L2a", "L3a")]
    data = []
    for g, col in ((CLOUD, "a"), (LOCAL, "b")):
        for e, n in g:
            rs = [runs.get((e, t)) for t in four]
            if all(r and r["effective_resolved"] == "True" for r in rs):
                data.append((n, sum(int(r["duration_s"]) for r in rs), col))
    data.sort(key=lambda d: d[1])
    return hbars(c, "How long the same four tasks took", ["Total time for L1a, L1b, L2a and L3a. Shorter is better.",
                 "Only agents that solved all four are shown. Swift-Qwen4 spent 1 h 45 min of its time waiting for its own commands."],
                 data, hm, [("a", "cloud model"), ("b", "local model")], [0, 3600, 7200], lambda t: f"{t // 3600} h")


def cost_chart(c):
    data = sorted(((dict(CLOUD)[r["executor"]], float(r["total_cost_api_usd"]), "a") for r in rows("leaderboard.csv")
                   if r["runs"] == "6"), key=lambda d: d[1])
    return hbars(c, "What all six tasks would cost through the API", ["Public list prices, US dollars. Local models have no price per token."],
                 data, lambda v: f"${v:.2f}", None, [0, 10, 20, 30], lambda t: f"${t}")


def smoke_chart(c):
    t = {}
    for r in rows("smoke4-local.csv"):
        t.setdefault((r["model"], r["engine"], r["gpu"]), []).append(r)
    two = "2x RTX 4060 Ti 16 GB"
    data = sorted(((f"{m} · {e}" + ("" if g == two else ", MI50"), sum(int(r["duration_s"]) for r in rs), "a" if g == two else "b",
                    f" · {sum(r['status'] == 'RESOLVED' for r in rs)} of 4") for (m, e, g), rs in t.items()), key=lambda d: d[1])
    return hbars(c, "Four small ABAP tasks (SMOKE-4) on home GPUs", ["Total time and tasks solved. Shorter is better, but only at the same number of solved tasks.",
                 "Cascade 3 was stopped at a 75-minute limit on three of the four tasks."],
                 data, hm, [("a", "two RTX 4060 Ti 16 GB"), ("b", "one AMD MI50 32 GB")], [0, 3600, 7200, 10800, 14400], lambda t: f"{t // 3600} h", x0=375, room=170)


def speed_chart(c):
    rs = rows("local-december.csv")
    panels = [("Typing speed", "tokens per second", "decode_tok_s_all_10", lambda v: f"{v:.0f}"),
              ("Text written", "thousand tokens", "output_tokens_8", lambda v: f"{v / 1000:.0f}K"),
              ("Time the model worked", "minutes", "model_time_s_8", lambda v: f"{v / 60:.0f} min")]
    s = Svg(c, 270, "Fast typing is not fast solving",
            "; ".join(f"{r['model']}: " + ", ".join(f"{p[0]} {p[3](float(r[p[2]]))}" for p in panels) for r in rs))
    s.head("Fast typing is not fast solving", ["Same PC, same agent settings. Text and time cover the eight tasks that all four models solved.",
                                              "Qwen4 types twice as fast as Glimmer but writes five times as much."])
    x0, pw = 228, 207
    for j, (name, unit, key, fmt) in enumerate(panels):
        x = x0 + j * pw
        s.text(x, 104, name, 13, "ink", weight=600); s.text(x, 121, unit, 12, "dim")
        mx = max(float(r[key]) for r in rs)
        for i, r in enumerate(rs):
            y, v = 134 + 30 * i, float(r[key])
            if j == 0:
                s.text(x0 - 12, y + 14, f"{r['model']} · {r['engine']}", 13, "ink", "end")
            w = (pw - 80) * v / mx
            s.bar(x, y, w, 18, "a"); s.text(x + w + 8, y + 14, fmt(v), 13, "ink", weight=600)
    return s


def main():
    os.makedirs(OUT, exist_ok=True)
    runs = first_runs()
    for mode, c in MODES.items():
        for name, svg in (("solved", solved_matrix(c, runs)), ("time", time_chart(c, runs)), ("cost", cost_chart(c)),
                          ("smoke4", smoke_chart(c)), ("speed", speed_chart(c))):
            svg.save(name, mode)
    print("wrote", len(os.listdir(OUT)), "files to docs/img")


if __name__ == "__main__":
    main()
