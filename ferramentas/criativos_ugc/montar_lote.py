# Monta os criativos 2-5 no padrao do criativo 1 v3. uso: python montar_lote.py c2 [c3 ...]
import os, sys, subprocess, json, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
L = "D:/producao/ciatica_fr/criativos/lote"; REFS = "D:/producao/ciatica_fr/criativos/refs"
W, H, FPS = 1080, 1920, 30
F_B = "C:/Windows/Fonts/segoeuib.ttf"
CFG = json.load(open(f"{L}/prompts.json", encoding="utf8"))
VENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "160k"]
def ff(*a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

def transcrever(D):
    p = f"{D}/falas.json"
    if os.path.exists(p): return json.load(open(p, encoding="utf8"))
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8"); out = {}
    for k in "AFGI":
        seg, _ = m.transcribe(f"{D}/{k}.mp4", language="fr", word_timestamps=True)
        out[k] = [(round(x.start, 2), round(x.end, 2), x.word.strip()) for s in seg for x in s.words]
    json.dump(out, open(p, "w", encoding="utf8"), ensure_ascii=False); return out

def achar(ws, palavra, depois=0.0):
    for a, b, w in ws:
        if a >= depois and w.lower().strip(".,!?«»").startswith(palavra.lower()): return a, b
    return None

def quebra(txt, maxc=21):
    txt = txt.replace("« ", "«\u00a0").replace(" »", "\u00a0»"); out, cur = [], ""
    for w in txt.split(" "):
        if cur and len(cur) + 1 + len(w) > maxc: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out

def montar(cx):
    C = CFG[cx]; D = f"{L}/{cx}"; T = f"{D}/tmp"; os.makedirs(T, exist_ok=True)
    FW = transcrever(D); OV = []
    def faixa(linhas, y, tam=86, fundo=(255, 255, 255, 255), cor=(0, 0, 0), nome="c"):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(F_B, tam)
        for i, l in enumerate(linhas):
            tw = d.textlength(l, font=f); px, alt = 32, int(tam * 1.34); x0 = (W - tw) / 2 - px; yy = y + i * (alt - 6)
            d.rounded_rectangle([x0, yy, x0 + tw + 2 * px, yy + alt], radius=24, fill=fundo)
            d.text((W / 2, yy + alt / 2 - 4), l, font=f, fill=cor, anchor="mm")
        p = f"{T}/{nome}.png"; im.save(p); return p
    def legenda(seg_t0, clip, txt, ini, fim, clip_t0, nome, y=1240):
        pal = txt.replace("« ", "«\u00a0").replace(" »", "\u00a0»").split(" ")
        fw = [w for w in FW[clip] if ini - 0.05 <= w[0] < fim]; N, M = len(pal), len(fw)
        if not M: return
        Ls = quebra(txt); blocos = [Ls[i:i + 2] for i in range(0, len(Ls), 2)]; k0 = 0
        for k, bl in enumerate(blocos):
            nw = len(" ".join(bl).split(" ")); k1 = k0 + nw
            a = fw[min(M - 1, int(k0 * M / N))][0]; b = fw[min(M - 1, int((k1 - 1) * M / N))][1] + 0.15
            if k == len(blocos) - 1: b += 0.3
            OV.append((faixa(bl, y, nome=f"{nome}_{k}"), seg_t0 + a - clip_t0, seg_t0 + b - clip_t0)); k0 = k1
    # tempos-chave
    A = FW["A"]; moi = achar(A, "moi") or (A[len(A) // 2][0], 0)
    read_end = max([b for a, b, w in A if a < moi[0]] or [moi[0] - 0.3]); a_end = A[-1][1]
    F_ = FW["F"]; ce = achar(F_, "ce", depois=3.0) or (F_[len(F_) // 2][0], 0); f_end = F_[-1][1]
    G_ = FW["G"]; gr = achar(G_, "grâce") or achar(G_, "grace") or (max(0, G_[0][0]) if G_ else 5.0, 0); g_end = (G_[-1][1] if G_ else dur(f"{D}/G.mp4") - 0.5)
    I_ = FW["I"]; lit = achar(I_, "lit") ; i_end = (lit[1] if lit else I_[-1][1])
    D1 = round(read_end + 0.35, 2); bd = dur(f"{D}/B.mp4")
    # s1: tela dividida
    ff("-t", str(D1), "-i", f"{D}/A.mp4", "-ss", "0.3", "-t", str(D1), "-i", f"{D}/B.mp4", "-filter_complex",
       "[0:v]scale=1080:1920,crop=1080:960:0:0,setsar=1[a];[1:v]scale=1080:1920,crop=1080:960:0:480,setsar=1[b];[a][b]vstack,drawbox=x=0:y=956:w=1080:h=8:color=white:t=fill[v];"
       "[0:a]volume=1.0[x];[1:a]volume=0.45[y];[x][y]amix=inputs=2:duration=first:normalize=0[au]", "-map", "[v]", "-map", "[au]", *VENC, f"{T}/s1.mp4")
    # s2: continuacao da crise + "moi aussi" (audio do A)
    m0 = max(read_end + 0.05, moi[0] - 0.15); d2 = round(a_end - m0 + 0.45, 2); b0 = 0.3 + D1
    ff("-ss", f"{b0:.2f}", "-i", f"{D}/B.mp4", "-ss", f"{m0:.2f}", "-t", str(d2), "-i", f"{D}/A.mp4", "-filter_complex",
       f"[0:v]scale=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=6,trim=0:{d2}[v];[1:a]volume=1.0,apad[x];[0:a]volume=0.4,apad[y];[x][y]amix=inputs=2:duration=first:normalize=0,atrim=0:{d2}[au]",
       "-map", "[v]", "-map", "[au]", "-t", str(d2), *VENC, f"{T}/s2.mp4")
    segs = [("s3", "F", 0.0, round(f_end + 0.4, 2)), ("s4", "G", 0.0, round(min(dur(f"{D}/G.mp4"), g_end + 0.5), 2)), ("s5", "I", 0.0, round(i_end + 0.5, 2))]
    for n, c, a, b in segs:
        ff("-ss", str(a), "-t", f"{b-a:.3f}", "-i", f"{D}/{c}.mp4", "-vf", "scale=1080:1920,setsar=1", "-af", "afade=t=in:d=0.06,afade=t=out:st=%.3f:d=0.15" % (b - a - 0.15), *VENC, f"{T}/{n}.mp4")
    ORD = ["s1", "s2", "s3", "s4", "s5"]; T0 = {}; t = 0
    for n in ORD: T0[n] = t; t += dur(f"{T}/{n}.mp4")
    open(f"{T}/l.txt", "w").write("".join(f"file '{T}/{n}.mp4'\n" for n in ORD))
    ff("-f", "concat", "-safe", "0", "-i", f"{T}/l.txt", *VENC, f"{T}/base.mp4")
    # caixinha
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); x0, y0, x1 = 60, 16, 1020
    fb = ImageFont.truetype(F_B, 50); fq = ImageFont.truetype(F_B, 38)
    pq = quebra(C["pergunta"], 34); rl = quebra(C["leitura"], 30)
    hh = 24 + len(pq) * 46 + 10; hb = 24 + len(rl) * 62 + 18
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 8, x1, y0 + hh + hb + 8], 40, fill=(0, 0, 0, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0, x1, y0 + hh + hb], 40, fill=(255, 255, 255, 255))
    d.rounded_rectangle([x0, y0, x1, y0 + hh + 30], 40, fill=(38, 38, 38, 255)); d.rectangle([x0, y0 + hh, x1, y0 + hh + 30], fill=(255, 255, 255, 255))
    for i, l in enumerate(pq): d.text((W / 2, y0 + 34 + i * 46), l, font=fq, fill=(255, 255, 255), anchor="mm")
    for i, l in enumerate(rl): d.text((W / 2, y0 + hh + 24 + i * 62 + 26), l, font=fb, fill=(0, 0, 0), anchor="mm")
    im.save(f"{T}/caixinha.png"); OV.append((f"{T}/caixinha.png", 0.0, D1))
    OV.append((faixa(["AVEC SCIATIQUE"], 1775, 80, fundo=(0, 0, 0, 235), cor=(255, 221, 0), nome="avec1"), 0.3, D1))
    OV.append((faixa(["AVEC SCIATIQUE"], 180, 80, fundo=(0, 0, 0, 235), cor=(255, 221, 0), nome="avec2"), T0["s2"], T0["s3"]))
    # textos das falas (do proprio prompt)
    def fala(prompt, ini_txt, fim_txt):
        i = prompt.find(ini_txt); j = prompt.find(fim_txt, i); return prompt[i:j + len(fim_txt)]
    pa = C["A"]; moi_txt = pa[pa.find("Moi aussi"):pa.find(" One continuous")]
    legenda(T0["s2"], "A", moi_txt, moi[0], 99, m0, "lmoi")
    pf = C["F"]; t1 = pf[pf.find("J'ai"):pf.find(" She sets")]; t2 = pf[pf.find("Ce qui a changé"):pf.find(" Exactly two")]
    legenda(T0["s3"], "F", (t1 + " " + t2).replace("l'exercice des trois minutes", "« l'exercice des 3 minutes »"), 0, 99, 0, "lf")
    pg = C["G"]; tg = pg[pg.find("Grâce"):pg.find(" Exactly two")]
    OV.append((faixa(["SANS SCIATIQUE"], 180, 80, fundo=(0, 0, 0, 235), cor=(90, 200, 255), nome="sans1"), T0["s4"], T0["s5"]))
    OV.append((faixa(quebra(C["rotulo"], 20), 1300, nome="rot"), T0["s4"] + 0.4, T0["s4"] + max(1.5, gr[0] - 0.1)))
    legenda(T0["s4"], "G", tg, gr[0] - 0.05, 99, 0, "lg")
    pi = C["I"]; ti = pi[pi.find("Touchez"):pi.find(" She nods")].replace("En savoir plus", "« En savoir plus »").replace("l'exercice des trois minutes", "« l'exercice des 3 minutes »")
    legenda(T0["s5"], "I", ti, 0, i_end + 0.1, 0, "li")
    OV.append((faixa(["L'exercice", "des 3 minutes"], 230, 96, fundo=(255, 221, 0, 255), nome="fim"), T0["s5"] + 0.2, t))
    # moldura do exercicio (so na frase do mecanismo)
    MW, MH = 500, 348
    ff("-ss", "2.5", "-t", "7", "-i", f"{REFS}/X1.mp4", "-vf", f"crop=720:500:0:500,scale={MW}:{MH},setsar=1", "-an", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", f"{T}/mini.mp4")
    bdp = Image.new("RGBA", (MW + 60, MH + 60), (0, 0, 0, 0)); g = ImageDraw.Draw(bdp)
    g.rounded_rectangle([18, 24, MW + 42, MH + 50], 26, fill=(0, 0, 0, 120)); bdp.filter(ImageFilter.GaussianBlur(10)).save(f"{T}/sombra.png")
    ins, fc, ult = [], [], "0:v"
    for i, (p, a, b) in enumerate(OV):
        ins += ["-i", p]; fc.append(f"[{ult}][{i+1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[v{i}]"); ult = f"v{i}"
    n0 = len(OV) + 1; ta = T0["s3"] + max(0, ce[0] - 0.3); tb = T0["s3"] + dur(f"{T}/s3.mp4") - 0.05; xm, ym = 70, 150
    ins += ["-i", f"{T}/sombra.png", "-stream_loop", "-1", "-i", f"{T}/mini.mp4"]
    fc.append(f"[{n0+1}:v]trim=0:{tb-ta:.2f},setpts=PTS-STARTPTS+{ta:.2f}/TB,format=yuva420p,fade=t=in:st={ta:.2f}:d=0.18:alpha=1[mv]")
    fc.append(f"[{ult}][{n0}:v]overlay={xm-16}:{ym-16}:enable='between(t,{ta:.2f},{tb:.2f})'[mb]")
    fc.append(f"[mb][mv]overlay={xm}:{ym}:eof_action=pass:enable='between(t,{ta:.2f},{tb:.2f})'[mm]")
    SAI = f"{L}/criativo{cx[1]}_v1.mp4"
    ff("-i", f"{T}/base.mp4", *ins, "-filter_complex", ";".join(fc), "-map", "[mm]", "-map", "0:a",
       "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", SAI)
    # folha de conferencia
    tt = [1.5, D1 - 0.5, T0["s2"] + 1.5, T0["s3"] + 2, ta + 1, T0["s4"] + 2, T0["s4"] + gr[0] + 1, T0["s5"] + 2]
    for k, x in enumerate(tt): ff("-ss", f"{x:.2f}", "-i", SAI, "-frames:v", "1", "-vf", "scale=180:320", f"{T}/q{k}.jpg")
    ff(*sum([["-i", f"{T}/q{k}.jpg"] for k in range(len(tt))], []), "-filter_complex", f"hstack=inputs={len(tt)}", f"{L}/folha_{cx}.jpg")
    print("OK", cx, round(dur(SAI), 2), {k: round(v, 2) for k, v in T0.items()}, "moi", moi[0], "ce", ce[0], "grace", gr[0], flush=True)

for cx in sys.argv[1:]: montar(cx)
