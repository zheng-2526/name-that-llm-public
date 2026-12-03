"""Single-answer, offline inference for the public v4 research edition."""
import argparse
import json
import unicodedata
from pathlib import Path

from reader import Model, mixed, score_rows
from text_language import language

ROOT = Path(__file__).resolve().parent
SCENES = {"auto": "来源未确定", "chat": "对话回答", "writing": "中文命题写作"}
REJECT = "证据不足"


class Detector:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.rules = json.loads((self.folder / "产品规则.json").read_text(encoding="utf-8"))["scopes"]
        self.models = {}

    def predict(self, text, scene="auto"):
        size = len(" ".join(unicodedata.normalize("NFKC", text).split()))
        if not 40 <= size <= 20000:
            return {"decision": REJECT, "reason": "当前评测覆盖 40 至 20,000 个字符的单条回答。"}
        lang = {"中文": "zh", "英文": "en"}.get(language(text))
        if not lang:
            return {"decision": REJECT, "reason": "当前评测覆盖单一中文或英文的自然语言回答。"}
        scopes = [key for key in self.rules if key.startswith(lang + "_") and
                  (scene == "auto" or key == lang + "_" + scene)]
        if not scopes:
            return {"decision": REJECT, "reason": "当前版本没有该语言和场景的发布规则。"}
        if lang not in self.models:
            self.models[lang] = Model(self.folder, lang)
        model = self.models[lang]
        lexical, style = model.components([text])
        results = []
        for key in scopes:
            rule = self.rules[key]
            probabilities = mixed(lexical, style, rule["weight"])
            decision = score_rows(probabilities, model.classes, rule["gates"], rule["offset"])[0][2]
            results.append({"scope": key, "decision": decision, "panel": rule["panel"],
                            "metrics": rule["metrics"], "families": list(rule["gates"])})
        if scene == "auto":
            return {"decision": REJECT, "reason": "来源未确定，请结合场景查看线索。", "scenarios": results}
        return results[0]


def describe(result):
    if "scenarios" in result:
        return result["reason"] + "\n\n" + "\n".join(
            r["panel"] + "　" + r["decision"] for r in result["scenarios"])
    if "metrics" not in result:
        return result["decision"] + "　" + result["reason"]
    m = result["metrics"]
    return (f"场景候选　{result['decision']}\n评测来源　{result['panel']}\n"
            f"独立复测　已知家族 {m['known']} 条，判断 {m['judged_known']} 条，正确 {m['correct']} 条。"
            f"候选外 {m['unknown']} 条，误认 {m['false_known']} 条。")


def window(detector):
    import tkinter as tk
    from tkinter import ttk, filedialog

    root = tk.Tk()
    root.title("Name That LLM · 多语言模型来源识别 v4.0.0")
    root.geometry("760x540")
    box = ttk.Frame(root, padding=18)
    box.pack(fill="both", expand=True)
    ttk.Label(box, text="回答来源识别", font=("Microsoft YaHei UI", 18, "bold")).pack(anchor="w")
    scene = ttk.Combobox(box, values=list(SCENES.values()), state="readonly", width=32)
    scene.current(0)
    scene.pack(anchor="w", pady=9)
    entry = tk.Text(box, wrap="word", height=10, undo=True, font=("Microsoft YaHei UI", 11))
    entry.pack(fill="both", expand=True)
    controls = ttk.Frame(box)
    controls.pack(fill="x", pady=8)
    status = tk.StringVar(value="粘贴一条回答，或导入 UTF-8 文本。")
    def run():
        try:
            status.set(describe(detector.predict(entry.get("1.0", "end-1c"), list(SCENES)[scene.current()])))
        except (ValueError, OSError) as exc:
            status.set("模型载入或推断失败　" + str(exc))
    def load_file():
        name = filedialog.askopenfilename(filetypes=[("UTF-8 文本", "*.txt"), ("所有文件", "*.*")])
        if name:
            try:
                text = Path(name).read_text(encoding="utf-8-sig")
            except (UnicodeError, OSError) as exc:
                status.set("读取失败　" + str(exc))
                return
            entry.delete("1.0", "end")
            entry.insert("1.0", text)
    ttk.Button(controls, text="识别回答", command=run).pack(side="left")
    ttk.Button(controls, text="导入文本", command=load_file).pack(side="left", padx=8)
    ttk.Label(box, textvariable=status, wraplength=675, justify="left").pack(anchor="w", fill="x")
    root.bind("<Control-Return>", lambda event: run())
    root.mainloop()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--scope", choices=SCENES, default="auto")
    parser.add_argument("--models", type=Path, default=ROOT / "models")
    args = parser.parse_args()
    detector = Detector(args.models)
    if not args.input:
        window(detector)
        return
    result = detector.predict(args.input.read_text(encoding="utf-8-sig"), args.scope)
    value = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.write_text(value, encoding="utf-8")
    else:
        print(value)


if __name__ == "__main__":
    main()

