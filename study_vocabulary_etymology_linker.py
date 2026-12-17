"""Link vocabulary words to roots and affixes to learn word families together."""
PARTS={"bio":"life","geo":"earth","photo":"light","tele":"far","micro":"small","auto":"self",
       "graph":"write/draw","scope":"look","logy":"study of","phone":"sound","therm":"heat","hydro":"water"}
WORDS=["biology","geography","photograph","telescope","microscope","autograph","telephone","thermometer","hydrology","geology","photosynthesis","biography"]
def decompose(word): return [(p,m) for p,m in PARTS.items() if p in word]
def families(words=WORDS):
    fam={}
    for w in words:
        for part,meaning in decompose(w): fam.setdefault(part,[]).append(w)
    return {p:sorted(set(ws)) for p,ws in fam.items() if len(set(ws))>=2}
def main():
    for w in WORDS:
        parts=", ".join(f"{p}={m}" for p,m in decompose(w)) or "no known part"
        print(f"{w:16} {parts}")
    print("\nWord families:")
    for part,ws in families().items(): print(f" {part} ({PARTS[part]}): {', '.join(ws)}")
    print("\nQuiz: which family does 'geology' belong to? Answer: geo = earth")
if __name__=="__main__": main()
