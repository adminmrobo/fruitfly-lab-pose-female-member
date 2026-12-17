# -*- coding: utf-8 -*-
"""뼈대 JSON(pose_extract.py 결과)과 판정표(lab_check.py pose 결과 CSV)를 data/library.json에 붙인다.

    python tools/attach_check.py --poses t8_poses.json --check t8_pose_check.csv

- 뼈대는 data/skeletons.json에 합쳐 넣는다 (같은 이름이 있으면 새 값으로 바꾼다).
- 판정표는 data/pose_check.csv에 합쳐 넣고, 그림마다 check(판정)·check_note(근거)를 단다.
- 뼈대에서 머리 관절(코·눈·귀 0~4)이 모두 그림 밖이면 frame_actual='crop', 아니면 'full'로 적는다.
"""
import argparse, csv, json, os


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--poses"); ap.add_argument("--check"); ap.add_argument("--root", default=".")
    a = ap.parse_args()
    lib_path = os.path.join(a.root, "data", "library.json")
    lib = json.load(open(lib_path, encoding="utf-8"))
    by_key = {it["src_key"] + (f"__v{it['variant']}" if it["variant"] > 1 else ""): it for it in lib["items"]}
    stem = lambda n: os.path.splitext(n)[0]

    if a.poses:
        sk_path = os.path.join(a.root, "data", "skeletons.json")
        old = json.load(open(sk_path, encoding="utf-8")) if os.path.exists(sk_path) else {"images": []}
        merged = {im["name"]: im for im in old["images"]}
        for im in json.load(open(a.poses, encoding="utf-8"))["images"]:
            merged[im["name"]] = im
        imgs = sorted(merged.values(), key=lambda im: im["name"])
        json.dump({"images": imgs}, open(sk_path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        for im in imgs:
            it = by_key.get(stem(im["name"]))
            if not it or not im["people"]:
                continue
            head = im["people"][0]["kp"][:5]
            out = all(y < 0 or y > im["h"] or x < 0 or x > im["w"] for x, y, c in head)
            it["frame_actual"] = "crop" if out else "full"
            it["people"] = len(im["people"])
        print("뼈대", len(imgs), "장 →", sk_path)

    if a.check:
        ck_path = os.path.join(a.root, "data", "pose_check.csv")
        rows = {}
        if os.path.exists(ck_path):
            for r in csv.DictReader(open(ck_path, encoding="utf-8-sig")):
                rows[(r["image"], r["person"])] = r
        for r in csv.DictReader(open(a.check, encoding="utf-8-sig")):
            rows[(r["image"], r["person"])] = r
        with open(ck_path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["image", "person", "판정", "근거"]); w.writeheader()
            for k in sorted(rows):
                w.writerow({c: rows[k][c] for c in ["image", "person", "판정", "근거"]})
        order = {"다시 뽑기": 0, "사람 확인": 1, "통과": 2}
        for (name, _), r in rows.items():
            it = by_key.get(stem(name))
            if not it:
                continue
            if "check" not in it or order.get(r["판정"], 9) < order.get(it["check"], 9):
                it["check"], it["check_note"] = r["판정"], r["근거"]
        print("판정", len(rows), "줄 →", ck_path)

    json.dump(lib, open(lib_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
