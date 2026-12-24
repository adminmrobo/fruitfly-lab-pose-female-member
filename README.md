# 초파리 연구실 · 포즈 프롬프트 라이브러리 (여성 식구)

포즈를 그림으로 요청할 때 **참고하는 용도**의 저장소입니다. 1순위는 **포즈와 포즈 프롬프트 문장**이고, 그림 192장은 그 문장으로 실제로 무엇이 나오는지 보여 주는 참고 자료입니다.

- 포즈 문장 6종(P01~P06) · 카메라 문장 4종(C1~C4) · 컷 문장 2종(A·B) — 원본: [`data/pose_prompts.json`](data/pose_prompts.json)
- 참고 그림: 하루·시아·모아·작화선생 4명 × 포즈 6 × 카메라 4 × 컷 2 = 192장 (로컬 Qwen-Image 2.1)
- 바로 보기: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/

> 🖥️ **이 저장소의 그림은 모두 로컬 Qwen-Image 2.1로 생성했습니다.** (회원님 서버 · RTX 5060 Ti · ComfyUI, API 키·외부 서비스 사용 없음) 갤러리의 모든 그림에도 `local Qwen 2.1` 표시가 붙어 있습니다.

## 쓰는 법

1. 위쪽에서 **포즈**(P01~P06)를 고른다.
2. 왼쪽 상자에서 **카메라 줄**을 누르거나, 아래 표의 왼쪽 열을 누른다.
3. 오른쪽 상자의 **바로 쓰는 포즈 프롬프트**를 "전체 복사"한다. 필요하면 공통 문장(배경·화풍·수위)도 넣는다.
4. 아래 표(카메라 4 × 식구 4)에서 그 문장으로 실제로 나온 그림을 확인한다. 그림을 누르면 뼈대와 판정, 원본 전체 프롬프트가 나온다.

포즈 프롬프트 상자 아래의 **카메라·모델 위치 대시보드**는 옆에서 본 개념도로 카메라가 어디서 어느 각도로 모델을 찍는지 보여 준다. 포즈·카메라를 바꾸면 카메라와 인물이 움직이며 바뀌고, 계기판(높이·거리·기울기)과 그 카메라로 실제로 나온 그림(뼈대 포함)이 함께 바뀐다. "▶ 카메라 C1→C4 돌려 보기"로 네 카메라를 차례로 볼 수 있다. 개념도의 치수는 이해를 돕는 값이며 실측이 아니다.

주소 끝에 `#P04/C2`처럼 붙이면 그 포즈·카메라로 바로 열린다. 식구별로 보려면 식구 단추를 누른다.

포즈 문장은 "she"로 써 두어 어느 여성 식구에게나 붙일 수 있다. 식구 설명 문장은 `pose_prompts.json`의 `characters`에 있다.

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

> **컷 B 안내** — 컷 B는 "어깨 아래부터 신발까지"로 잘라 달라고 요청했지만, 96장 중 2장만 얼굴이 잘렸고 94장은 얼굴까지 나온 전신 그림입니다. 대부분은 같은 포즈 · 카메라의 다른 시드 한 장으로 쓰면 됩니다. C4도 실제로는 C3보다 조금 더 낮은 정도로 나왔습니다.
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## 폴더 구조

```
.
├─ index.html                 # 갤러리 (GitHub Pages 진입점)
├─ data/
│  ├─ pose_prompts.json       # ★ 포즈·카메라·컷·공통 문장 (이 저장소의 핵심)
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
