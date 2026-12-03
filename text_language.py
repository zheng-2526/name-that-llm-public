import re

HAN = re.compile(r"[\u3400-\u9fff]")
ENG = re.compile(r"\b(?:a|an|the|in|of|and|with|from|that|this|these|those|then|but|you|we|they|your|their|was|has|is|are|can|to|for|as|its|it|on|at|into|by|one|when|which)\b", re.I)
WORDS = re.compile(r"[a-zA-Z]+")
CODE = re.compile(r"(?m)^\s*(?:def |import |from \w+ import|class \w+[:(]|function |const |#include|SELECT .+ FROM|if\s*\(|return[ (]|public static|//|</?\w+[ >])", re.I)
FENCE = re.compile(r"\x60{3}[^\n]*\n(.*?)(?:\x60{3}|\Z)",re.S)

def language(text):
    blocks = FENCE.findall(text)
    if sum(map(len,blocks)) > len(text)*0.53 or (len(CODE.findall(text)) >= 3 and len(CODE.findall(text))*3 >= len(text.splitlines())):
        return "代码为主"
    t = FENCE.sub(" ",text)
    n = len(HAN.findall(t))
    w = len(WORDS.findall(t))
    if re.search(r"[\u3041-\u30ff\uac00-\ud7a3]",t) and not ENG.search(t):
        return "其他"
    if n >= 6 and w >= 9 and n >= w*.36 and len(ENG.findall(t)) >= 3:
        return "混合"
    if n >= 4 and n > w*1.3:
        return "中文"
    hits = len(ENG.findall(t))
    if hits >= 2 and w >= 5 and w > n:
        return "英文"
    if re.search(r"[\u0400-\u052f\u0600-\u06ff\u0900-\u097f]",t) and hits < 2:
        return "其他"
    return "不确定"


