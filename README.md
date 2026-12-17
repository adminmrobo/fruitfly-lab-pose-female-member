# 초파리 연구실 · 여성 식구 포즈 라이브러리

「초파리 연구실」 여성 식구 4명(하루·시아·모아·작화선생)의 **포즈 그림 192장**을 모은 저장소입니다.
[표정 라이브러리](https://adminmrobo.github.io/fruitfly-lab-expressions/)와 같은 틀로 만들었고, 표정 대신 **포즈**를 다룹니다. 앞으로 포즈 라이브러리의 바탕 자료로 씁니다.

- 식구 4명 × 포즈 6종(P01~P06) × 카메라 높이 4가지(C1~C4) × 컷 2개(A·B)
- 화풍: 깔끔한 애니메이션 일러스트(로컬 Qwen-Image 2.1, RTX 5060 Ti)
- `index.html`을 열면 갤러리에서 그림·포즈 설명·생성 프롬프트·시드를 바로 볼 수 있습니다
- 바로 보기: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/

## 포즈와 카메라

| ID | 포즈 | | ID | 카메라 |
|---|---|---|---|---|
| P01 | 서 있기 | | C1 | 눈높이 |
| P02 | 걷기 | | C2 | 내려다봄 |
| P03 | 의자에 앉기 | | C3 | 올려다봄 |
| P04 | 점프 | | C4 | 바닥에서 올려다봄 |
| P05 | 벽에 기대기 | | | |
| P06 | 쪼그려 앉기 | | | |

자세한 ID 규칙과 프롬프트 문장은 [`specs/POSES.md`](specs/POSES.md)에 있습니다.

> **컷 B 안내** — 컷 B는 "어깨 아래부터 신발까지"로 잘라 달라고 요청했지만, 96장 중 2장만 얼굴이 잘렸고 94장은 얼굴까지 나온 전신 그림입니다. 대부분은 같은 칸의 다른 시드 한 장으로 쓰면 됩니다. C4도 실제로는 C3보다 조금 더 낮은 정도로 나왔습니다.
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## 폴더 구조

```
.
├─ index.html                 # 갤러리 (GitHub Pages 진입점)
├─ data/
│  ├─ library.json            # 그림 192장 목록 (ID·포즈·카메라·컷·시드·프롬프트)
│  ├─ skeletons.json          # 뼈대 17점 (192장) — 갤러리에서 겹쳐 보기
│  └─ pose_check.csv          # 뼈대 검사 판정표
├─ images/<식구>/             # P04_jump__C2_high__A.webp (832×1216)
│  └─ thumb/                  # 같은 이름, 폭 320
├─ refs/                      # 생성에 쓴 얼굴 참고 그림 + 아바타
├─ specs/POSES.md             # ID 체계
├─ gen/                       # 7-8 묶음 작업 꾸러미 (jobs, log, 실행 안내)
└─ tools/
   ├─ build_library.py        # out 폴더 → images/ + data/library.json
   ├─ pose_extract.py         # 그림 → 뼈대 JSON (회원님 서버에서 실행)
   └─ attach_check.py         # 뼈대 JSON·판정표 → data/ 에 합치기
```

원본 PNG(장당 약 1.2MB, 228MB)는 저장소에 넣지 않고 WebP(품질 88, 같은 크기)로 바꿔 넣었습니다. 원본과는 `src_key`(예: `t8_haru_jump_high_full`)로 이어집니다.

## 다음 묶음 넣기

```bash
# 1) 그림 넣기 (같은 ID가 있으면 바꾸고, 없으면 덧붙임)
python tools/build_library.py out_22 --jobs gen/jobs_XX.jsonl --log gen/log_XX.csv --batch XX

# 2) 뼈대 뽑기 (회원님 서버, 첫 실행 때 모델을 내려받음)
pip install rtmlib onnxruntime opencv-python
python tools/pose_extract.py out_22 --jobs gen/jobs_XX.jsonl --out t9_poses.json
python lab_check.py pose t9_poses.json            # → 판정표 CSV

# 3) 뼈대·판정표 합치기
python tools/attach_check.py --poses t9_poses.json --check t9_pose_check.csv
```

갤러리의 큰 그림에서 **뼈대 겹쳐 보기**가 기본으로 켜져 있습니다.

## 출처

- 작업 묶음: ai_series_03 7-8 뼈대 검사 시험지 (2026-12-17, 192장, 장당 30~95초)
- 저자: 안상선 ((주)M-Robo 대표)
