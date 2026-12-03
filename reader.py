"""Shared offline train/inference representation for single-answer attribution."""
import hashlib
import json
import re
import unicodedata
import zlib
from collections import Counter
from pathlib import Path

import numpy as np

DIM=1<<17
TOK=re.compile(r"[a-z]+(?:'[a-z]+)?|\d+|[\u3400-\u9fff]|[^\s\w]",re.I)
LINE=re.compile(r"^\s*(#{1,6}|[-*•]|[0-9]+[.、)]|[一二三四五六七八九十]+[、.])",re.M)
PUNCT="，。！？；：、（）《》【】—…*#,.!?:;()[]-\"'\u201c\u201d\n"
def lex(text):
    s=unicodedata.normalize("NFKC",text).casefold()
    s=s if len(s)<=3600 else s[:2400]+"\n"+s[-1200:]
    tokens=[("#num" if t[0].isdigit() else t) for t in TOK.findall(s)]
    counts=Counter(tokens)
    counts.update("b"+a+"\x1f"+b for a,b in zip(tokens,tokens[1:]))
    counts.update("t"+a+"\x1f"+b+"\x1f"+c for a,b,c in zip(tokens,tokens[1:],tokens[2:]))
    for edge,span in (("start",tokens[:30]),("end",tokens[-24:])):
        counts.update(edge+x for x in span)
        counts.update(edge+a+" "+b for a,b in zip(span,span[1:]))
    return counts

def lexical_row(text):
    hashed=Counter()
    for token,num in lex(text).items():
        hashed[zlib.crc32(token.encode("utf8"))&(DIM-1)]+=num
    keys=np.fromiter(hashed,dtype=np.int32)
    vals=1+np.log(np.fromiter(hashed.values(),dtype=np.float32))
    return keys,vals

def style(text,patterns):
    n=max(1,len(text))
    out=[]
    for pat in patterns:
        count=len(pat.findall(text));out.extend((int(count>0),1000*count/n))
    lines=np.asarray([len(l) for l in text.splitlines()] or [0])
    out.extend([np.log1p(len(text)),np.log1p(len(text.split())),np.log1p(len(lines)),lines.mean(),lines.std(),
                sum(c.isupper() for c in text)/n,sum(c.isdigit() for c in text)/n,sum(ord(c)>127 for c in text)/n,
                sum(unicodedata.category(c).startswith('P') for c in text)/n])
    for char in PUNCT:
        out.append(1000*text.count(char)/n)
    sentences=[len(s.strip()) for s in re.split(r"[.!?。！？\n]+",text) if s.strip()] or [0]
    out.extend([len(sentences)*1000/n,np.mean(sentences),np.std(sentences),max(sentences),len(LINE.findall(text))*1000/n,
                len(set(text))/n,len(re.findall(r"[.!?。！？]\s*\n",text))*1000/n,
                len(re.findall(r"[a-z][\u3400-\u9fff]|[\u3400-\u9fff][a-z]",text,re.I))*1000/n])
    return np.asarray(out,dtype=np.float32)

def softmax(logits):
    logits=logits-logits.max(axis=-1,keepdims=True)
    exp=np.exp(logits);return exp/exp.sum(axis=-1,keepdims=True)

class Model:
    def __init__(self,folder,lang):
        self.folder=Path(folder);self.lang=lang
        meta=json.loads((self.folder/(lang+"_模型.json")).read_text(encoding="utf8"))
        path=self.folder/(lang+"_模型.npz")
        with path.open("rb") as stream:
            if hashlib.file_digest(stream,"sha256").hexdigest()!=meta["sha256"]:raise ValueError("模型文件校验失败")
        with np.load(path,allow_pickle=False) as ar:self.a={k:ar[k] for k in ar.files}
        self.classes=meta["classes"];self.patterns=[re.compile(v) for v in meta["patterns"]]
    def forest(self,style_values):
        a=self.a;nodes=np.broadcast_to(a["roots"],(len(style_values),len(a["roots"]))).copy()
        row=np.arange(len(style_values))[:,None]
        for _ in range(int(a["depth"].item())+1):
            feature=a["feature"][nodes];active=feature>=0
            if not active.any():break
            left=style_values[row,feature.clip(min=0)]<=a["cut"][nodes]
            nodes=np.where(active,np.where(left,a["left"][nodes],a["right"][nodes]),nodes)
        return a["value"][nodes].mean(axis=1)
    def components(self,texts):
        linear=[];styles=[]
        for text in texts:
            keys,values=lexical_row(text)
            values=values*self.a["idf"][keys];values/=max(1e-12,np.linalg.norm(values))
            linear.append(self.a["bias"]+self.a["weights"][:,keys]@values)
            styles.append(style(text,self.patterns))
        return softmax(np.asarray(linear)*2.0),self.forest(np.asarray(styles))

def mixed(linear,trees,weight):
    # Combine independent lexical and formatting evidence in log probability space.
    return softmax((1-weight)*np.log(linear.clip(1e-8))+weight*np.log(trees.clip(.0001)))

def score_rows(probs,classes,gates,offset):
    best=probs.argmax(axis=1);ordered=np.sort(probs,axis=1)
    confidence=ordered[:,-1]+.40*(ordered[:,-1]-ordered[:,-2])
    results=[]
    for i,k in enumerate(best):
        name=classes[k];gate=gates.get(name,9.)
        results.append((name,float(confidence[i]),name if confidence[i]>=gate+offset else "证据不足"))
    return results

