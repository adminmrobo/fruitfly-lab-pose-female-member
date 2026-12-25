# index.html 위쪽에 1~5 순서(연구실 설명 → 구조도 → 과정 → 나온 그림 → 분석 결과)를 넣는다. <!--TOP--> ~ <!--/TOP--> 사이를 매번 새로 씀.
import json, csv, os, statistics as S, collections as C, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(f"{ROOT}/data/library.json", encoding="utf-8"))["items"]
PP = json.load(open(f"{ROOT}/data/pose_prompts.json", encoding="utf-8"))
V = {}
for r in csv.DictReader(open(f"{ROOT}/data/pose_check.csv", encoding="utf-8-sig")):
    V.setdefault(r["image"], r)
verd = lambda i: V.get(i["src_file"], {}).get("판정", "기록 없음")
CNT = C.Counter(verd(i) for i in L)
SEC = [i["seconds"] for i in L]
CUTB_FACE_CUT = 2  # README · 페이지 안내에 적힌 사람 확인 결과(컷 B 96장 중 얼굴이 잘린 그림)
LAB = {"doctor": "박사", "haru": "조수 하루", "fruitfly": "초파리", "jupanbot": "주판봇"}
NAME = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생"}

def intro():
    talk = [
        ("haru", "박사님, 이 라이브러리는 뭐 하는 곳이에요?"),
        ("doctor", "포즈를 그림으로 요청할 때 <b>그대로 복사해 쓰는 문장</b>을 모아 둔 곳이야. 포즈 6종 · 카메라 4종 · 컷 2종 문장이 있고, 그 문장으로 실제로 어떤 그림이 나오는지 식구 네 명(하루 · 시아 · 모아 · 작화선생)으로 다 그려 봤어."),
        ("jupanbot", "6 × 4 × 2 × 4명이니까 192장! 전부 잘 나왔겠죠?"),
        ("fruitfly", f"그건 확인해 봐야지. 그림마다 관절 17점을 찾아서 비율을 쟀어. <b>통과 {CNT['통과']}</b> · <b>사람 확인 {CNT['사람 확인']}</b> · <b>다시 뽑기 {CNT['다시 뽑기']}</b>장이었어. 그리고 문장대로 안 나온 것도 있어. 컷 B는 '어깨 아래만' 요청했는데 96장 중 {CUTB_FACE_CUT}장만 그렇게 나왔어."),
        ("haru", "그림은 어디서 그렸어요?"),
        ("doctor", f"전부 내 책상 위 컴퓨터(RTX 5060 Ti, 로컬 Qwen-Image-2.1)야. 한 장에 중앙값 {S.median(SEC):.1f}초, 192장에 모두 {sum(SEC)/60:.0f}분쯤 걸렸어."),
        ("fruitfly", "아래 순서대로 보면 돼요. 2 구조도 → 3 직접 돌려 보는 과정 → 4 실제로 나온 그림 → 5 분석 결과 → 6 라이브러리에서 골라 복사하기."),
    ]
    rows = "".join(f'<div class="say"><img src="refs/lab/{c}.webp" alt="{LAB[c]}"><div><b class="nm">{LAB[c]}</b><p>{t}</p></div></div>' for c, t in talk)
    return f'<section class="tp"><h2 class="sh"><span class="no">1</span>연구실에서 쉽게 — 이 라이브러리가 하는 일</h2><div class="talk">{rows}</div></section>'

def diagram():
    def box(n, x, y, w, t, d, col, fill="#fff", tc="#1d1b20"):
        return (f'<g class="nd" data-n="{n}" data-x="{x}" data-y="{y}" data-w="{w}"><rect x="{x}" y="{y}" width="{w}" height="58" rx="12" fill="{fill}" stroke="{col}" stroke-width="1.5"/>'
                f'<text x="{x+w/2}" y="{y+24}" font-size="15" font-weight="700" text-anchor="middle" fill="{tc}">{t}</text>'
                f'<text x="{x+w/2}" y="{y+44}" font-size="12.5" text-anchor="middle" fill="{tc}" opacity=".85">{d}</text></g>')
    def ar(d, e, col="#8a8580"):
        return f'<path class="ed" data-e="{e}" d="{d}" fill="none" stroke="{col}" stroke-width="2" marker-end="url(#ahp)"/>'
    o = ['<defs><marker id="ahp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1L9 5L1 9" fill="none" stroke="context-stroke" stroke-width="1.8"/></marker><clipPath id="avcp"><circle cx="22" cy="22" r="21"/></clipPath></defs>']
    o += [box("pose", 10, 10, 185, "포즈 문장 6", "P01 서 있기 ~ P06 쪼그려 앉기", "#8a8580"),
          box("cam", 210, 10, 185, "카메라 문장 4", "C1 눈높이 ~ C4 바닥에서", "#8a8580"),
          box("cut", 410, 10, 185, "컷 문장 2", "A 전신 · B 어깨 아래 요청", "#8a8580"),
          box("face", 610, 10, 190, "식구 얼굴 그림 4", "하루 · 시아 · 모아 · 작화선생", "#8a8580")]
    o += [ar("M102 68 L300 116", "pose-prompt"), ar("M302 68 L360 116", "cam-prompt"), ar("M502 68 L450 116", "cut-prompt"), ar("M705 68 L510 116", "face-prompt")]
    o.append(box("prompt", 255, 120, 300, "프롬프트 조립", "공통 문장 + 식구 + 포즈 + 카메라 + 컷", "#1d1b20"))
    o.append(ar("M405 178 L405 216", "prompt-qwen", "#2b6cb0"))
    o.append(box("qwen", 225, 220, 360, "로컬 Qwen-Image-2.1", "RTX 5060 Ti 16GB · 25단계 · 한 장 중앙값 %.1f초" % S.median(SEC), "#2b6cb0", "#2b6cb0", "#fff"))
    o.append(ar("M330 278 L210 316", "qwen-img", "#2b6cb0"))
    o.append(box("img", 40, 320, 300, "그림 192장", "6 포즈 × 4 카메라 × 2 컷 × 4명", "#2b6cb0"))
    o.append(ar("M340 349 L466 349", "img-check", "#e67700"))
    o.append(box("check", 470, 320, 300, "뼈대 검사", f"통과 {CNT['통과']} · 사람 확인 {CNT['사람 확인']} · 다시 뽑기 {CNT['다시 뽑기']}", "#e67700"))
    o.append(ar("M620 378 L520 416", "check-lib", "#2f9e44"))
    o.append(box("lib", 255, 420, 300, "포즈 라이브러리", "골라서 문장을 복사해 쓰기", "#2f9e44", "#2f9e44", "#fff"))
    o.append('<g id="avp" style="opacity:0"><circle cx="22" cy="22" r="23" fill="#fff" stroke="#1d1b20" stroke-width="1.5"/><image id="avpimg" href="refs/lab/doctor.webp" x="0" y="0" width="44" height="44" clip-path="url(#avcp)"/></g>')
    svg = f'<svg id="ovp" viewBox="0 -24 810 516" role="img" aria-label="포즈 라이브러리 구조도" font-family="IBM Plex Sans KR, system-ui, sans-serif">{"".join(o)}</svg>'
    tour = [
        ("pose", [], "doctor", "박사", "포즈 6종을 영어 한 문장씩 적었어. 주어를 'she'로 써 두어서 어느 여성 식구에게나 그대로 붙일 수 있어."),
        ("cam", [], "fruitfly", "초파리", "카메라는 네 가지야. 눈높이 · 내려다봄 · 올려다봄 · 바닥에서 올려다봄. 다만 C4는 요청만큼 낮지 않고 C3보다 조금 더 낮은 정도로 나왔어."),
        ("cut", [], "jupanbot", "주판봇", f"컷 A는 전신, 컷 B는 '어깨 아래부터 신발까지'! …라고 요청했는데, 96장 중 {CUTB_FACE_CUT}장만 얼굴이 잘렸고 나머지는 전신으로 나왔어."),
        ("face", [], "haru", "조수 하루", "식구마다 얼굴 그림 한 장과 머리 · 옷 설명 문장을 넣었어요. 얼굴 생김새는 그림을, 포즈 · 옷은 문장을 따르게 했어요."),
        ("prompt", ["pose-prompt", "cam-prompt", "cut-prompt", "face-prompt"], "doctor", "박사", "공통 문장(화풍 · 배경 · 수위 기준)에 식구 · 포즈 · 카메라 · 컷 문장을 이어 붙이면 프롬프트가 완성돼. 실제로 넣은 문장은 아래 3번에서 볼 수 있어."),
        ("qwen", ["prompt-qwen"], "jupanbot", "주판봇", f"그림은 내 책상 위 RTX 5060 Ti에서 Qwen-Image-2.1이 25단계로 그려. 한 장 중앙값 {S.median(SEC):.1f}초, 192장에 {sum(SEC)/60:.0f}분쯤!"),
        ("img", ["qwen-img"], "haru", "조수 하루", f"그렇게 나온 그림이 <b>192장</b>이에요. 포즈 6 × 카메라 4 × 컷 2 × 식구 4명, 조합마다 한 장씩이에요. 컷 B는 대부분 전신으로 나와서 같은 포즈 · 카메라의 다른 시드 한 장처럼 쓰면 돼요. 그림마다 시드와 걸린 시간이 기록돼 있어요."),
        ("check", ["img-check"], "fruitfly", "초파리", f"다 그린 그림은 관절 17점으로 비율을 재. 아이처럼 잡히면 다시 뽑기, 경계면 사람 확인이야. 내려다본 C2에서 표시가 가장 많이 붙었어(원근 때문에 머리가 커 보여서)."),
        ("lib", ["check-lib"], "haru", "조수 하루", "마지막으로 맨 아래 라이브러리에서 포즈 · 카메라를 고르고 문장을 복사해 쓰면 돼요. 판정 표시도 함께 보여요!"),
    ]
    js = json.dumps([dict(n=n, e=e, c=c, who=w, t=t) for n, e, c, w, t in tour], ensure_ascii=False)
    script = '''<script>(function(){const T=%s;const S=document.getElementById("ovp");let i=-1,timer=null;
const dots=document.getElementById("pdots");dots.innerHTML=T.map((_,k)=>`<i data-k="${k}"></i>`).join("");const btn=document.getElementById("pplay");
function stop(l){if(timer){clearInterval(timer);timer=null}btn.textContent=l}
function show(k){i=(k+T.length)%%T.length;const st=T[i];S.classList.add("touring");
 S.querySelectorAll(".nd").forEach(g=>g.classList.toggle("on",g.dataset.n===st.n));S.querySelectorAll(".ed").forEach(p=>p.classList.toggle("flow",st.e.includes(p.dataset.e)));
 const av=document.getElementById("avp");document.getElementById("avpimg").setAttribute("href","refs/lab/"+st.c+".webp");
 const g=S.querySelector(`.nd[data-n="${st.n}"]`);av.style.opacity=1;av.setAttribute("transform",`translate(${+g.dataset.x + +g.dataset.w-26},${+g.dataset.y-24})`);
 document.getElementById("pface").src="refs/lab/"+st.c+".webp";document.getElementById("pwho").textContent=st.who;
 const tx=document.getElementById("ptxt");tx.innerHTML=st.t;tx.classList.remove("fadein");void tx.offsetWidth;tx.classList.add("fadein");
 dots.querySelectorAll("i").forEach((d,k)=>d.classList.toggle("on",k===i))}
function play(){if(timer){stop("▶ 이어 듣기");return}if(i<0||i===T.length-1)i=-1;show(i+1);btn.textContent="⏸ 멈춤";timer=setInterval(()=>{if(i>=T.length-1){stop("▶ 다시 듣기");return}show(i+1)},7000)}
btn.onclick=play;document.getElementById("pnext").onclick=()=>{stop("▶ 이어 듣기");show(i+1)};document.getElementById("pprev").onclick=()=>{stop("▶ 이어 듣기");show(i<=0?0:i-1)};
dots.onclick=e=>{const d=e.target.closest("i");if(d){stop("▶ 이어 듣기");show(+d.dataset.k)}};
S.querySelectorAll(".nd").forEach(g=>{g.style.cursor="pointer";g.onclick=()=>{const k=T.findIndex(t=>t.n===g.dataset.n);if(k>=0){stop("▶ 이어 듣기");show(k)}}});
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting&&i<0){play();io.disconnect()}})},{threshold:.5});io.observe(S)})();</script>''' % js
    ctl = ('<div class="tour"><div class="tbub"><img id="pface" src="refs/lab/doctor.webp" alt=""><div><b id="pwho" class="nm">박사</b><p id="ptxt">▶ 설명 듣기를 누르면 연구실 식구들이 구조도를 한 단계씩 설명합니다. 상자를 눌러도 됩니다.</p></div></div>'
           '<div class="tctl"><button id="pprev">◀ 이전</button><button id="pplay" class="on">▶ 설명 듣기</button><button id="pnext">다음 ▶</button><span id="pdots" class="tdots"></span></div></div>')
    return f'<section class="tp"><h2 class="sh"><span class="no">2</span>구조도 — 문장에서 라이브러리까지</h2><div class="dgp">{svg}{ctl}</div>{script}</section>'

def process():
    return ('<section class="tp"><h2 class="sh"><span class="no">3</span>포즈 그림 한 장이 만들어지는 과정</h2>'
            '<p class="small mute">식구 · 포즈 · 카메라 · 컷을 고르고 ▶ 실행을 누르면, 위쪽에는 GPU 안에서 일어나는 일이, 아래쪽에는 문장 → 프롬프트 → 그림 → 뼈대 검사 순서가 같은 시계로 켜집니다. 처음 보이는 예는 하루 · 점프 · 내려다봄입니다.</p>'
            '<div class="refmore"><b>로컬로 그림을 만드는 과정을 더 자세히 보려면</b><a href="https://adminmrobo.github.io/ai_series_03/">그림 한 장은 GPU 안에서 어떻게 만들어질까? (생성형 AI 시리즈 03)</a> — 잡음 걷기 · VAE · 그래픽 메모리 등 GPU 안의 원리를 처음부터 설명<a href="https://adminmrobo.github.io/drawing_lab_local_qwen21/">내 컴퓨터로 캐릭터 그리기 (드로잉 연구실 · 로컬 그림편)</a> — 설치, 명령 창에서 그리기, Qwen-Image-Edit-2511과 2.1 비교, 로컬의 한계</div>'
            '<iframe id="poseSim" src="process.html?embed=full#haru-P04-C2-A" title="포즈 그림 과정 시뮬레이터" loading="lazy" style="width:100%;height:1300px;border:1px solid var(--line);border-radius:12px;background:#fff"></iframe>'
            '<script>addEventListener("message",e=>{if(e.data&&e.data.poseSimHeight)document.getElementById("poseSim").style.height=(e.data.poseSimHeight+4)+"px"})</script></section>')

def examples():
    def card(i, cap):
        vd = verd(i)
        return f'<figure><div class="gt"><img src="{i["thumb"]}" alt="{i["id"]}" loading="lazy"><span class="qtag">local Qwen21로 생성</span></div><figcaption>{cap}<br><span class="vb v-{vd.replace(" ", "")}">{vd}</span></figcaption></figure>'
    cams = {c["id"]: c["ko"] for c in PP["cameras"]}
    row1 = [i for i in L if i["char"] == "haru" and i["pose_id"] == "P04" and i["cut"] == "A"]
    row1.sort(key=lambda i: i["camera_id"])
    row2 = [i for i in L if i["pose_id"] == "P04" and i["camera_id"] == "C1" and i["cut"] == "A"]
    row2.sort(key=lambda i: list(NAME).index(i["char"]))
    r1 = "".join(card(i, f'{i["camera_id"]} {cams[i["camera_id"]]}') for i in row1)
    r2 = "".join(card(i, NAME[i["char"]]) for i in row2)
    return (f'<section class="tp"><h2 class="sh"><span class="no">4</span>이 과정으로 나온 그림</h2>'
            f'<div class="exb"><div class="exh"><b>같은 문장, 카메라만 바꾸기</b><span>하루 · P04 점프 · 컷 A</span></div><div class="exr4">{r1}</div></div>'
            f'<div class="exb"><div class="exh"><b>같은 문장, 식구만 바꾸기</b><span>P04 점프 · C1 눈높이 · 컷 A</span></div><div class="exr4">{r2}</div></div></section>')

def results():
    bc = C.defaultdict(C.Counter)
    for i in L: bc[i["camera_id"]][verd(i)] += 1
    cams = {c["id"]: c["ko"] for c in PP["cameras"]}
    tr = "".join(f'<tr><th>{k} {cams[k]}</th><td>{bc[k]["통과"]}</td><td>{bc[k]["사람 확인"]}</td><td>{bc[k]["다시 뽑기"]}</td><td>{bc[k]["통과"]/sum(bc[k].values())*100:.0f}%</td></tr>' for k in sorted(bc))
    return f"""<section class="tp"><h2 class="sh"><span class="no">5</span>분석 결과 — 지금까지 확인된 것</h2>
<table class="rtp"><thead><tr><th>카메라 (각 48장)</th><th>통과</th><th>사람 확인</th><th>다시 뽑기</th><th>통과 비율</th></tr></thead><tbody>{tr}</tbody>
<tfoot><tr><th>모두 192장</th><td>{CNT['통과']}</td><td>{CNT['사람 확인']}</td><td>{CNT['다시 뽑기']}</td><td>{CNT['통과']/len(L)*100:.0f}%</td></tr></tfoot></table>
<ul class="small">
<li><b>내려다본 C2</b>에서 표시가 가장 많이 붙었습니다(사람 확인 {bc['C2']['사람 확인']} · 다시 뽑기 {bc['C2']['다시 뽑기']}). 위에서 보면 원근 때문에 머리가 크게 잡혀, 뼈대 검사기가 아이 비율로 읽기 쉽습니다.</li>
<li><b>다시 뽑기 {CNT['다시 뽑기']}장</b> 중 4장이 벽에 기대기(P05), 4장이 작화선생입니다. 이 조합은 다른 시드로 다시 그리는 편이 좋습니다.</li>
<li><b>컷 B</b>는 '어깨 아래만'을 요청했지만 96장 중 {CUTB_FACE_CUT}장만 얼굴이 잘렸습니다. 얼굴을 뺀 그림이 필요하면 전신 그림을 잘라 쓰는 편이 빠릅니다.</li>
<li><b>카메라 C4</b>(바닥에서 가파르게)는 C3보다 조금 더 낮은 정도로 나왔습니다. 문장만으로는 극단적인 앵글이 잘 나오지 않습니다.</li>
<li><b>시간:</b> 한 장 중앙값 {S.median(SEC):.1f}초(최소 {min(SEC):.1f} · 최대 {max(SEC):.1f}), 192장 합계 {sum(SEC)/60:.0f}분 — 모두 로컬 RTX 5060 Ti, 외부 서비스 사용 없음.</li>
</ul></section>
<h2 class="sh libh"><span class="no">6</span>포즈 라이브러리 — 골라서 복사해 쓰기</h2>"""

CSS = """<style>
.tp{max-width:1360px;margin:18px auto 8px;padding:0 32px}.libh{max-width:1360px;margin:26px auto 0;padding:0 32px}
.sh{font-size:20px;margin:26px 0 10px}.sh .no{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:50%;background:var(--fg);color:#fff;font-size:15px;margin-right:9px;vertical-align:2px}
.talk{display:flex;flex-direction:column;gap:8px;max-width:960px}.say{display:flex;gap:10px;align-items:flex-start}
.say img{width:46px;height:46px;border-radius:50%;object-fit:cover;flex:none;border:1px solid var(--line);background:#fff}
.say div{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:7px 12px}.nm{font-size:12px;color:var(--mute)}.say p{margin:2px 0 0}
.dgp{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px}.dgp svg{width:100%;height:auto}
.tour{margin-top:10px;border-top:1px solid var(--line);padding-top:10px}.tbub{display:flex;gap:10px;align-items:flex-start;min-height:74px}
.tbub img{width:52px;height:52px;border-radius:50%;object-fit:cover;border:1px solid var(--line);flex:none}.tbub p{margin:2px 0 0;font-size:15px}
.tctl{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-top:6px}.tctl button{font:inherit;font-size:13px;border:1px solid var(--line);background:#fff;border-radius:999px;padding:4px 12px;cursor:pointer}.tctl button.on{background:var(--fg);color:#fff;border-color:var(--fg)}
.tdots{display:flex;gap:5px;margin-left:8px}.tdots i{width:9px;height:9px;border-radius:50%;background:#d9d5cf;cursor:pointer}.tdots i.on{background:var(--fg)}
.fadein{animation:tfade .45s ease}@keyframes tfade{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
#ovp .nd,#ovp .ed{transition:opacity .35s}#ovp.touring .nd{opacity:.28}#ovp.touring .nd.on{opacity:1}#ovp .nd.on rect{stroke-width:3;filter:drop-shadow(0 3px 8px rgba(0,0,0,.18))}
#ovp.touring .ed{opacity:.2}#ovp.touring .ed.flow{opacity:1;stroke-dasharray:7 6;animation:edflow 1s linear infinite;stroke-width:2.6}@keyframes edflow{to{stroke-dashoffset:-26}}#avp{transition:transform .5s ease,opacity .3s}
.exb{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:10px 0}.exh{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline}.exh span{color:var(--mute);font-size:13px}
.exr4,.exr6{display:grid;gap:10px;margin-top:8px}.exr4{grid-template-columns:repeat(4,1fr)}.exr6{grid-template-columns:repeat(6,1fr)}
.exb figure{margin:0;text-align:center}.exb img{width:100%;border-radius:8px;background:#f6f5f2}.gt{position:relative}.gt img{display:block}.exb figcaption{font-size:12px;color:var(--mute);margin-top:4px}
.vb{display:inline-block;margin-top:3px;padding:1px 8px;border-radius:999px;color:#fff;font-size:11px}.v-통과{background:#2f9e44}.v-사람확인{background:#e67700}.v-다시뽑기{background:#c92a2a}
.refmore{margin:10px 0 12px;padding:10px 14px;border:1px solid var(--line);border-left:4px solid #2b6cb0;border-radius:10px;background:var(--panel,#fff);font-size:13.5px;line-height:1.6}.refmore b{display:block;margin-bottom:2px}.refmore a{display:block;color:#1971c2;font-weight:600}
.rtp{border-collapse:collapse;background:var(--panel);border:1px solid var(--line);font-size:14px;margin:6px 0 10px}.rtp th,.rtp td{padding:6px 14px;border-bottom:1px solid var(--line);text-align:left}.rtp tfoot th,.rtp tfoot td{font-weight:700}
@media(max-width:720px){nav .tabs{max-width:100%;min-width:0}nav .in{min-width:0}.tp,.libh{padding:0 14px}.exr4{grid-template-columns:1fr 1fr}.exr6{grid-template-columns:repeat(3,1fr)}.rtp{font-size:12px}.rtp th,.rtp td{padding:5px 6px}}
</style>"""

def main():
    p = f"{ROOT}/index.html"; s = open(p, encoding="utf-8").read()
    block = "<!--TOP-->" + CSS + intro() + diagram() + process() + examples() + results() + "<!--/TOP-->"
    if "<!--TOP-->" in s:
        a = s.index("<!--TOP-->"); b = s.index("<!--/TOP-->") + len("<!--/TOP-->"); s = s[:a] + block + s[b:]
    else:
        s = s.replace("</header>\n", "</header>\n" + block + "\n", 1)
    open(p, "w", encoding="utf-8").write(s); print("index.html top updated", dict(CNT))

if __name__ == "__main__":
    main()
