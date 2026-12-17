# -*- coding: utf-8 -*-
"""Qwen 결과 폴더(out_NN)를 포즈 라이브러리 형식으로 넣는다.

    python tools/build_library.py out_21 --jobs gen/jobs_7-8.jsonl --log gen/log_7-8.csv --batch 7-8

- 이미지: images/<식구>/<포즈ID>_<포즈>__<카메라ID>_<카메라>__<컷>.webp (원본 크기) + thumb/ 같은 이름 (폭 320)
- 목록:   data/library.json  (같은 키가 있으면 새 값으로 바꾸고, 없으면 덧붙인다)
- 원본 PNG는 저장소에 넣지 않는다. 키(src_key)로 jobs·log·pose_extract 결과와 이어진다.
"""
import argparse, csv, json, os, re, sys
from PIL import Image

CHARS = ["haru", "sia", "moa", "teacher"]
POSES = {"stand": "P01", "walk": "P02", "sit": "P03", "jump": "P04", "lean": "P05", "squat": "P06"}
CAMS = {"eye": "C1", "high": "C2", "low": "C3", "vlow": "C4"}
FRAMES = {"full": "A", "crop": "B"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder"); ap.add_argument("--jobs", required=True); ap.add_argument("--log")
    ap.add_argument("--batch", required=True); ap.add_argument("--root", default=".")
    ap.add_argument("--quality", type=int, default=88)
    a = ap.parse_args()

    jobs = {}
    for l in open(a.jobs, encoding="utf-8-sig"):
        if l.strip():
            j = json.loads(l); jobs[j["key"]] = j
    log = {}
    if a.log:
        for r in csv.DictReader(open(a.log, encoding="utf-8-sig")):
            log[r["key"]] = r

    lib_path = os.path.join(a.root, "data", "library.json")
    lib = json.load(open(lib_path, encoding="utf-8")) if os.path.exists(lib_path) else {"items": []}
    by_id = {it["id"]: it for it in lib["items"]}

    n = 0
    for name in sorted(os.listdir(a.folder)):
        if not name.lower().endswith((".png", ".jpg", ".webp")):
            continue
        stem = os.path.splitext(name)[0]
        m = re.match(r"(.+?)(?:__v(\d+))?$", stem)
        key, var = m.group(1), int(m.group(2) or 1)
        j = jobs.get(key)
        if not j:
            print("jobs에 없는 파일, 건너뜀:", name); continue
        d = j["design"]
        pid, cid, fid = POSES[d["pose"]], CAMS[d["camera"]], FRAMES[d["frame"]]
        iid = f'{d["char"]}-{pid}-{cid}-{fid}' + (f"-v{var}" if var > 1 else "")
        fname = f'{pid}_{d["pose"]}__{cid}_{d["camera"]}__{fid}' + (f"_v{var}" if var > 1 else "") + ".webp"
        out_dir = os.path.join(a.root, "images", d["char"])
        os.makedirs(os.path.join(out_dir, "thumb"), exist_ok=True)
        im = Image.open(os.path.join(a.folder, name)).convert("RGB")
        im.save(os.path.join(out_dir, fname), "WEBP", quality=a.quality, method=4)
        w, h = im.size
        tw = 320
        im.resize((tw, round(h * tw / w)), Image.LANCZOS).save(os.path.join(out_dir, "thumb", fname), "WEBP", quality=82, method=4)
        lg = log.get(key, {})
        seed = re.search(r"seed (\d+)", lg.get("message", ""))
        by_id[iid] = {
            "id": iid, "char": d["char"], "pose": d["pose"], "pose_id": pid,
            "camera": d["camera"], "camera_id": cid, "frame": d["frame"], "cut": fid, "variant": var,
            "image": f'images/{d["char"]}/{fname}', "thumb": f'images/{d["char"]}/thumb/{fname}',
            "w": w, "h": h, "batch": a.batch, "src_key": key, "src_file": name,
            "engine": lg.get("model") or j.get("engine"), "quality": lg.get("quality"),
            "seed": int(seed.group(1)) if seed else None,
            "seconds": float(lg["seconds"]) if lg.get("seconds") else None,
            "time": lg.get("time"), "refs": j.get("refs", []), "prompt": j["prompt"],
        }
        n += 1
    order = {c: i for i, c in enumerate(CHARS)}
    lib["items"] = sorted(by_id.values(), key=lambda it: (order.get(it["char"], 99), it["pose_id"], it["camera_id"], it["cut"], it["variant"]))
    os.makedirs(os.path.dirname(lib_path), exist_ok=True)
    json.dump(lib, open(lib_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{n}장 넣음 → {lib_path} (전체 {len(lib['items'])}장)")


if __name__ == "__main__":
    main()
