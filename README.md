**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 초파리 연구실 · 포즈 프롬프트 라이브러리 (여성 식구)

포즈를 그림으로 요청할 때 **참고하는 용도**의 저장소입니다. 1순위는 **포즈와 포즈 프롬프트 문장**이고, 그림 192장은 그 문장으로 실제로 무엇이 나오는지 보여 주는 참고 자료입니다.

- 포즈 문장 6종(P01~P06) · 카메라 문장 4종(C1~C4) · 컷 문장 2종(A·B) — 원본: [`data/pose_prompts.json`](data/pose_prompts.json)
- 참고 그림: 하루·시아·모아·작화선생 4명 × 포즈 6 × 카메라 4 × 컷 2 = 192장 (로컬 Qwen-Image 2.1)
- 바로 보기: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/

> 🖥️ **이 저장소의 그림은 모두 로컬 Qwen-Image 2.1로 생성했습니다.** (회원님 서버 · RTX 5060 Ti · ComfyUI, API 키·외부 서비스 사용 없음) 갤러리의 모든 그림에도 `local Qwen21로 생성` 표시가 붙어 있습니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# Fruit Fly Lab · Pose Prompt Library (female family members)

This repository is a **reference** for requesting poses as images. The first priority is the **poses and pose prompt sentences**; the 192 images are reference material showing what actually comes out of those sentences.

- Six pose sentences (P01–P06) · four camera sentences (C1–C4) · two cut sentences (A·B) — source: [`data/pose_prompts.json`](data/pose_prompts.json)
- Reference images: Haru · Sia · Moa · Art Teacher, 4 people × 6 poses × 4 cameras × 2 cuts = 192 images (local Qwen-Image 2.1)
- View directly: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html

> 🖥️ **All images in this repository were generated with local Qwen-Image 2.1.** (Your server · RTX 5060 Ti · ComfyUI; no API keys or external services used.) Every image in the gallery is tagged `Made with local Qwen21`.

## Language

This series is available in the Korean original and six translated versions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner in the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visit to the Korean page, if your browser language is supported, you are moved to that language version. Opening a translated address keeps that version.
- Add `?lang=en` (or similar) at the end of the address to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html) |
| Русский | `index.ru.html` | [View directly](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View directly](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html) |
<!-- /i18n:langtable -->

## How to use

1. At the top, choose a **pose** (P01–P06).
2. In the left box, click a **camera row**, or click the left column of the table below.
3. Click "Copy all" on the **ready-to-use pose prompt** in the right box. If needed, include the shared sentences too (background, style, adult-content standard).
4. In the table below (4 cameras × 4 members), check the images that sentence actually produced. Click an image to see its skeleton, verdict, and the full original prompt.

The **camera and model position dashboard** under the pose prompt box is a side-view concept diagram showing where the camera is and from what angle it shoots the model. Change the pose or camera and the camera and figure move to match, and the gauges (height, distance, tilt) and the actual image from that camera (with skeleton) update together. "▶ Cycle cameras C1→C4" shows all four in turn. The dimensions in the diagram are for understanding, not measurements.

Add something like `#P04/C2` at the end of the address to open directly at that pose and camera. To view by family member, press the member button.

Pose sentences are written with "she", so they can be attached to any female family member. Character description sentences are in `characters` in `pose_prompts.json`.

## Poses and cameras

| ID | Pose | | ID | Camera |
|---|---|---|---|---|
| P01 | Standing | | C1 | Eye level |
| P02 | Walking | | C2 | Looking down |
| P03 | Sitting on a chair | | C3 | Looking up |
| P04 | Jumping | | C4 | Looking up from the floor |
| P05 | Leaning on a wall | | | |
| P06 | Crouching | | | |

For detailed ID rules and prompt sentences, see [`specs/POSES.md`](specs/POSES.md).

> **Cut B note** — Cut B asked for a crop "from below the shoulders to the shoes," but of 96 images only 2 cut off the face; 94 show the face in a full-body image. For most cases, use one different seed of the same pose and camera. C4 also came out only slightly lower than C3.
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## Folder structure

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

The original PNGs (about 1.2MB each, 228MB total) are not stored in the repository; they are converted to WebP (quality 88, same size). They link to the originals by `src_key` (e.g. `t8_haru_jump_high_full`).

## Adding the next batch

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

In the gallery's large image view, **skeleton overlay** is on by default.

## Sources

- Work batch: ai_series_03 7-8 skeleton check test paper (2026-12-17, 192 images, 30–95s each)
- Author: Ahn Sangsun (CEO, M-Robo Inc.)

---

<a id="zh"></a>

# 果蝇实验室 · 姿势提示词库（女性角色）

这是在请求生成姿势图时**供参考使用**的存储库。首要内容是**姿势和姿势提示词句子**，192 张图片则是展示这些句子实际会生成什么样图片的参考资料。

- 姿势句 6 种（P01~P06）· 镜头句 4 种（C1~C4）· 取景句 2 种（A·B）— 原始文件：[`data/pose_prompts.json`](data/pose_prompts.json)
- 参考图：河鲁（Haru）·西娅·茉雅·作画老师 4 人 × 姿势 6 × 镜头 4 × 取景 2 = 192 张（本地 Qwen-Image 2.1）
- 直接查看：https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html

> 🖥️ **本仓库的图片全部由本地 Qwen-Image 2.1 生成。**（您的服务器 · RTX 5060 Ti · ComfyUI，未使用 API 密钥或外部服务）图库中的所有图片都带有 `本地 Qwen21 生成` 标记。

## 语言

本系列提供韩语原版和 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为支持的语言，将自动切换到该语言版本。若通过译文地址进入，则直接打开。
- 在网址末尾添加 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html) |
<!-- /i18n:langtable -->

## 使用方法

1. 在顶部选择**姿势**（P01~P06）。
2. 点击左侧框中的**镜头行**，或点击下表左列。
3. 复制右侧框中的**即用姿势提示词**（点击"复制全文"）。如需要，也可加入公共句（背景·画风·尺度）。
4. 在下表（4 种镜头 × 4 位角色）中确认用该句子实际生成的图片。点击图片可查看骨架、判定以及原始完整提示词。

姿势提示词框下方的**镜头·模特位置仪表盘**以侧视示意图展示镜头从哪里、以什么角度拍摄模特。更改姿势或镜头时，镜头和人物会随之移动，仪表盘（高度·距离·倾斜）以及该镜头实际生成的图片（含骨架）也会同步更新。点击 "▶ 依次查看镜头 C1→C4" 可按顺序浏览四个镜头。示意图中的尺寸仅供理解，并非实测值。

在网址末尾添加 `#P04/C2` 等参数，即可直接打开对应的姿势和镜头。要按角色查看，请点击角色按钮。

姿势句使用 "she" 书写，因此可以套用到任何女性角色上。角色说明句位于 `pose_prompts.json` 的 `characters` 中。

## 姿势与镜头

| ID | 姿势 | | ID | 镜头 |
|---|---|---|---|---|
| P01 | 站立 | | C1 | 平视 |
| P02 | 行走 | | C2 | 俯视 |
| P03 | 坐在椅子上 | | C3 | 仰视 |
| P04 | 跳跃 | | C4 | 从地面仰视 |
| P05 | 靠墙 | | | |
| P06 | 蹲下 | | | |

详细的 ID 规则与提示词句子见 [`specs/POSES.md`](specs/POSES.md)。

> **取景 B 说明** — 取景 B 要求"从肩下到鞋"裁切，但 96 张中只有 2 张切掉了脸，其余 94 张都是包含脸的全身图。大多数情况下，可使用相同姿势·镜头的其他种子图片。C4 实际上也只比 C3 略低一些。
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## 文件夹结构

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

原始 PNG（每张约 1.2MB，共 228MB）未放入仓库，已转换为 WebP（质量 88，尺寸不变）。与原图通过 `src_key`（例如 `t8_haru_jump_high_full`）对应。

## 添加下一批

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

图库中的大图默认开启**骨架叠加显示**。

## 出处

- 工作批次：ai_series_03 7-8 骨架检查试卷（2026-12-17，192 张，每张 30~95 秒）
- 作者：Ahn Sangsun（(株)M-Robo 代表）

---

<a id="ja"></a>

# ショウジョウバエ研究室 · ポーズプロンプトライブラリ（女性の家族）

ポーズを絵で頼むときに**参考として使うためのリポジトリ**です。第一は**ポーズとポーズプロンプトの文**で、192枚の絵は、その文で実際に何が出るかを示す参考資料です。

- ポーズ文6種（P01〜P06）· カメラ文4種（C1〜C4）· カット文2種（A・B） — 元ファイル: [`data/pose_prompts.json`](data/pose_prompts.json)
- 参考画像：ハル・シア・モア・作画先生の4人 × ポーズ6 × カメラ4 × カット2 = 192枚（ローカル Qwen-Image 2.1）
- すぐ見る: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html

> 🖥️ **このリポジトリの絵はすべてローカルのQwen-Image 2.1で生成しました。**（お客様のサーバー · RTX 5060 Ti · ComfyUI、APIキーや外部サービスは未使用）ギャラリーのすべての絵にも `ローカルQwen21で生成` の表示が付いています。

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ったとき、ブラウザの言語が対応言語ならその言語版へ移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html) |
<!-- /i18n:langtable -->

## 使い方

1. 上で**ポーズ**（P01〜P06）を選びます。
2. 左のボックスの**カメラの行**を押すか、下の表の左の列を押します。
3. 右のボックスの**そのまま使うポーズプロンプト**を「全文コピー」します。必要なら共通文（背景・画風・露出）も入れます。
4. 下の表（カメラ4 × 家族4）で、その文で実際に出た絵を確認します。絵を押すと骨格・判定・元の全文プロンプトが出ます。

ポーズプロンプトのボックスの下にある**カメラ・モデル位置ダッシュボード**は、横から見た概念図で、カメラがどこからどの角度でモデルを撮っているかを示します。ポーズ・カメラを変えると、カメラと人物が動いて変わり、計器（高さ・距離・傾き）と、そのカメラで実際に出た絵（骨格を含む）も一緒に変わります。「▶ カメラ C1→C4 を見る」で4つのカメラを順番に見られます。概念図の寸法は理解のための値で、実測ではありません。

アドレスの末尾に `#P04/C2` のように付けると、そのポーズ・カメラですぐ開きます。家族ごとに見るには家族のボタンを押します。

ポーズ文は「she」と書いてあるので、どの女性の家族にも付けられます。家族の説明文は `pose_prompts.json` の `characters` にあります。

## ポーズとカメラ

| ID | ポーズ | | ID | カメラ |
|---|---|---|---|---|
| P01 | 立つ | | C1 | 目の高さ |
| P02 | 歩く | | C2 | 見下ろし |
| P03 | 椅子に座る | | C3 | 見上げ |
| P04 | ジャンプ | | C4 | 床からの見上げ |
| P05 | 壁にもたれる | | | |
| P06 | しゃがむ | | | |

ID ルールとプロンプト文の詳細は [`specs/POSES.md`](specs/POSES.md) にあります。

> **カットBの注意** — カットBは「肩の下から靴まで」で切るよう頼みましたが、96枚のうち顔が切れたのは2枚だけで、94枚は顔まで入った全身の絵です。多くは同じポーズ・カメラの別シードの1枚として使えます。C4も実際にはC3より少しだけ低い程度に出ました。
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## フォルダ構成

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

元のPNG（1枚約1.2MB、合計228MB）はリポジトリに入れず、WebP（品質88、同じサイズ）に変換して入れました。元の絵とは `src_key`（例: `t8_haru_jump_high_full`）でつながっています。

## 次の束を入れる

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

ギャラリーの大きな絵では**骨格の重ね表示**が標準で有効になっています。

## 出典

- 作業の束: ai_series_03 7-8 骨格チェック試験用紙（2026-12-17、192枚、1枚30〜95秒）
- 著者: Ahn Sangsun（株式会社M-Robo 代表）

---

<a id="uz"></a>

# Drozofila laboratoriyasi · Poza prompti kutubxonasi (ayol oila a'zolari)

Bu omborxona pozani rasm sifatida soʻrashda **maslahat uchun** ishlatiladi. 1-darajali manba **poza va poza prompt matnlari**, 192 ta rasm esa shu matnlar bilan haqiqatda nima chiqishini koʻrsatuvchi namunalar.

- Poza gaplari 6 tur (P01~P06) · kamera gaplari 4 tur (C1~C4) · kadr gaplari 2 tur (A·B) — manba: [`data/pose_prompts.json`](data/pose_prompts.json)
- Namuna rasmlar: Haru·Sia·Moa·rassom ustoz 4 kishi × poza 6 × kamera 4 × kadr 2 = 192 rasm (mahalliy Qwen-Image 2.1)
- Koʻrish: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html

> 🖥️ **Bu omborxonadagi barcha rasmlar mahalliy Qwen-Image 2.1 bilan yaratilgan.** (Sizning serveringiz · RTX 5060 Ti · ComfyUI, API kalit yoki tashqi xizmat ishlatilmagan) Galereyadagi har bir rasmda ham `Lokal Qwen21 yaratgan` belgisi bor.

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro'yxatidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirilganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi sahifaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tildagi fayllar `nom.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html) |
<!-- /i18n:langtable -->

## Qanday ishlatiladi

1. Yuqoridan **poza** (P01~P06) ni tanlang.
2. Chapdagi quti yoki pastdagi jadvalning chap ustunidagi **kamera qatori**ni bosing.
3. Oʻngdagi quti dagi **tayyor poza prompti**ni "Toʻliq nusxalash" qiling. Kerak boʻlsa umumiy matnni (fon · uslub · erotik chegara) ham qoʻshing.
4. Pastdagi jadvalda (kamera 4 × oila a'zosi 4) shu matn bilan haqiqatda chiqqan rasmlarni tekshiring. Rasmni bossangiz skelet, hukm va asl toʻliq prompt chiqadi.

Poza prompti qutisi ostidagi **kamera · model joylashuvi panelı** yon tomondan konseptual koʻrinishda kameraning modelni qayerdan va qanday burchakda suratga olayotganini koʻrsatadi. Poza yoki kamerani oʻzgartirsangiz kamera va odam harakatlanadi, oʻlchagichlar (balandlik · masofa · qiyalik) va shu kamera bilan chiqqan haqiqiy rasm (skelet bilan) birga oʻzgaradi. "▶ Kamera C1→C4 ni koʻrish" bilan toʻrtala kamerani ketma-ket koʻrish mumkin. Konseptual chizmadagi oʻlchamlar tushunish uchun berilgan qiymatlar, oʻlchangan emas.

Manzil oxiriga `#P04/C2` kabi qoʻshilsa, oʻsha poza va kamera bilan darhol ochiladi. Oila a'zosi boʻyicha koʻrish uchun oila tugmasini bosing.

Poza gaplari "she" bilan yozilgan, shuning uchun istalgan ayol oila a'zosiga qoʻllash mumkin. Oila a'zosi tavsif matnlari `pose_prompts.json` dagi `characters` da.

## Poza va kamera

| ID | Poza | | ID | Kamera |
|---|---|---|---|---|
| P01 | Turish | | C1 | Koʻz balandligi |
| P02 | Yurish | | C2 | Tepadan |
| P03 | Stulda oʻtirish | | C3 | Pastdan |
| P04 | Sakrash | | C4 | Yerdan pastdan |
| P05 | Devorga suyanish | | | |
| P06 | Chokka tushish | | | |

ID qoidalari va prompt matnlari batafsil [`specs/POSES.md`](specs/POSES.md) da.

> **Kadr B izohi** — Kadr B "belkacha poyabzalgacha" kesilsin deb soʻralgan, lekin 96 rasmdan faqat 2 tasida yuz kesilgan, 94 tasi yuzi bilan toʻliq boy chiqqan. Koʻpchilik holda bir xil poza · kameraning boshqa seed rasmi bilan ishlatish mumkin. C4 ham aslida C3 dan biroz pastroq darajada chiqdi.
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## Papka tuzilmasi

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

Asl PNG (har biri taxminan 1.2MB, jami 228MB) omborga joylanmadi, oʻrniga WebP (sifat 88, oʻsha oʻlcham) qilib joylandi. Asl fayl bilan `src_key` (masalan `t8_haru_jump_high_full`) orqali bogʻlanadi.

## Keyingi toʻplamni qoʻshish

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

Galereyadagi katta rasmda **skelet ustma-ust koʻrinishi** standart holda yoqilgan.

## Manba

- Ish toʻplami: ai_series_03 7-8 skelet tekshiruvi sinovi (2026-12-17, 192 rasm, har biri 30~95 soniya)
- Muallif: Ahn Sangsun ((M-Robo kompaniyasi rahbari))

---

<a id="ru"></a>

# Лаборатория дрозофил · библиотека промптов поз (женские персонажи)

Это репозиторий для **справки при запросе поз** в изображениях. Главное — **позы и фразы промптов поз**, а 192 изображения — справочный материал, показывающий, что реально получается с этими фразами.

- 6 фраз позы (P01–P06) · 4 фразы камеры (C1–C4) · 2 фразы кадра (A·B) — исходник: [`data/pose_prompts.json`](data/pose_prompts.json)
- Справочные изображения: Харю · Сия · Моа · Учитель-художник, 4 персонажа × 6 поз × 4 камеры × 2 кадра = 192 изображения (локальный Qwen-Image 2.1)
- Открыть: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html

> 🖥️ **Все изображения в этом репозитории созданы локально с Qwen-Image 2.1.** (ваш сервер · RTX 5060 Ti · ComfyUI, без API-ключей и внешних сервисов). На всех изображениях галереи стоит метка `Локально · Qwen21`.

## Язык

Эта серия доступна на корейском (оригинал) и шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переводится на этот язык. Если открыт адрес перевода, он открывается как есть.
- Добавьте `?lang=en` (например) в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html) |
<!-- /i18n:langtable -->

## Как пользоваться

1. Сверху выберите **позу** (P01–P06).
2. В левом окне нажмите **строку камеры** или ячейку в левом столбце таблицы ниже.
3. В правом окне нажмите «Копировать всё» для **готового промпта позы**. При необходимости добавьте общие фразы (фон, стиль, границы откровенности).
4. В таблице ниже (4 камеры × 4 персонажа) посмотрите, какие изображения реально получились с этим промптом. Нажмите на изображение, чтобы увидеть скелет, вердикт и полный исходный промпт.

Под окном промпта позы **панель положения камеры и модели** показывает схему сбоку: откуда и под каким углом камера снимает модель. При смене позы или камеры камера и фигура двигаются, и меняются шкалы (высота, расстояние, наклон), а также изображение, которое получилось с этой камерой (включая скелет). Кнопка «▶ Просмотр C1→C4» показывает четыре камеры по очереди. Размеры на схеме нужны для наглядности и не являются измерениями.

Добавьте `#P04/C2` в конец адреса, чтобы сразу открыть нужную позу и камеру. Чтобы посмотреть по персонажам, нажмите кнопку нужного персонажа.

Фразы позы написаны с «she», поэтому их можно применить к любому женскому персонажу. Описания персонажей находятся в `characters` файла `pose_prompts.json`.

## Позы и камеры

| ID | Поза | | ID | Камера |
|---|---|---|---|---|
| P01 | Стоит | | C1 | Уровень глаз |
| P02 | Идёт | | C2 | Сверху вниз |
| P03 | Сидит на стуле | | C3 | Снизу вверх |
| P04 | Прыжок | | C4 | От пола вверх |
| P05 | Прислонилась к стене | | | |
| P06 | На корточках | | | |

Подробные правила ID и тексты промптов — в [`specs/POSES.md`](specs/POSES.md).

> **Примечание о кадре B** — кадр B запрашивался как «от плеч вниз до обуви», но из 96 изображений только 2 обрезаны по лицу, а 94 — полный рост с лицом. В большинстве случаев используйте один другой сид для той же позы и камеры. C4 тоже получилась менее низкой, чем C3, примерно чуть ниже.
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## Структура папок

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

Исходные PNG (около 1.2 МБ каждый, всего 228 МБ) не хранятся в репозитории — они конвертированы в WebP (качество 88, тот же размер). Связь с оригиналом — через `src_key` (например, `t8_haru_jump_high_full`).

## Добавление следующей партии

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

В большом изображении галереи по умолчанию включено **наложение скелета**.

## Источник

- Пакет работ: ai_series_03 — контрольная работа по проверке скелетов 7-8 (2026-12-17, 192 изображения, 30–95 с на изображение)
- Автор: Ahn Sangsun (генеральный директор M-Robo)

---

<a id="vi"></a>

# Phòng thí nghiệm ruồi giấm · Thư viện prompt tư thế (nhân vật nữ)

Đây là kho **dùng làm tham khảo** khi yêu cầu tư thế bằng ảnh. Điều quan trọng nhất là **tư thế và câu prompt tư thế**; 192 ảnh là tài liệu tham khảo cho thấy câu đó thực sự tạo ra điều gì.

- Câu tư thế 6 loại (P01~P06) · câu camera 4 loại (C1~C4) · câu cắt 2 loại (A·B) — gốc: [`data/pose_prompts.json`](data/pose_prompts.json)
- Ảnh tham chiếu: Haru · Sia · Moa · Giáo viên họa 4 nhân vật × 6 tư thế × 4 camera × 2 cắt = 192 ảnh (Qwen-Image 2.1 cục bộ)
- Xem trực tiếp: https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html

> 🖥️ **Mọi ảnh trong kho này đều được tạo bằng Qwen-Image 2.1 cục bộ.** (máy chủ của bạn · RTX 5060 Ti · ComfyUI, không dùng API key hay dịch vụ bên ngoài). Mọi ảnh trong thư viện đều có nhãn `Tạo bằng Qwen21 cục bộ`.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: dùng ô 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì tự chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem trực tiếp |
|---|---|---|
| 한국어 | `index.html` | [Xem trực tiếp](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.html) |
| English | `index.en.html` | [Xem trực tiếp](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.en.html) |
| 中文 | `index.zh.html` | [Xem trực tiếp](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem trực tiếp](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem trực tiếp](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.uz.html) |
| Русский | `index.ru.html` | [Xem trực tiếp](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem trực tiếp](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/index.vi.html) |
<!-- /i18n:langtable -->

## Cách dùng

1. Ở phía trên, chọn **tư thế** (P01~P06).
2. Nhấn một dòng **camera** trong hộp bên trái, hoặc cột bên trái của bảng dưới.
3. Nhấn "Sao chép toàn bộ" **câu prompt tư thế dùng ngay** trong hộp bên phải. Nếu cần, thêm cả câu chung (nền · phong cách · mức độ).
4. Trong bảng dưới (4 camera × 4 nhân vật), kiểm tra ảnh thực tế tạo ra từ câu đó. Nhấn vào ảnh để xem khung xương, phán định và toàn bộ prompt gốc.

**Bảng vị trí camera·nhân vật** dưới hộp prompt tư thế là sơ đồ nhìn từ bên hông, cho thấy camera đặt ở đâu và góc nào chụp nhân vật. Khi đổi tư thế hoặc camera, camera và nhân vật di chuyển theo, đồng hồ đo (chiều cao·khoảng cách·độ nghiêng) và ảnh thực tế (kèm khung xương) của camera đó cũng đổi theo. Nhấn "▶ Xem C1→C4" để lần lượt xem bốn camera. Số đo trên sơ đồ chỉ để dễ hiểu, không phải số đo thực.

Thêm `#P04/C2` vào cuối địa chỉ để mở thẳng với tư thế·camera đó. Để xem theo từng nhân vật, nhấn nút nhân vật.

Câu tư thế dùng "she" nên có thể gắn cho bất kỳ nhân vật nữ nào. Câu mô tả nhân vật nằm trong `characters` của `pose_prompts.json`.

## Tư thế và camera

| ID | Tư thế | | ID | Camera |
|---|---|---|---|---|
| P01 | Đứng | | C1 | Ngang tầm mắt |
| P02 | Đi bộ | | C2 | Nhìn từ trên xuống |
| P03 | Ngồi ghế | | C3 | Nhìn từ dưới lên |
| P04 | Nhảy | | C4 | Từ đáy lên |
| P05 | Tựa tường | | | |
| P06 | Ngồi xổm | | | |

Quy tắc ID chi tiết và câu prompt nằm trong [`specs/POSES.md`](specs/POSES.md).

> **Ghi chú cắt B** — Cắt B yêu cầu "từ dưới vai đến chân", nhưng trong 96 ảnh chỉ 2 ảnh bị cắt mặt, 94 ảnh ra toàn thân có mặt. Phần lớn có thể dùng một ảnh với seed khác cho cùng tư thế·camera. C4 thực tế cũng chỉ thấp hơn C3 một chút.
>
> **판정** — 뼈대 검사 결과 통과 159 · 사람 확인 27 · 다시 뽑기 6장입니다. 갤러리 카드에 표시가 붙고, 판정별로 걸러 볼 수 있습니다. 자세한 기준은 [`specs/POSES.md`](specs/POSES.md#판정-뼈대-검사)에 있습니다.

## Cấu trúc thư mục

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

Ảnh PNG gốc (khoảng 1.2MB mỗi ảnh, tổng 228MB) không đưa vào kho mà đổi sang WebP (chất lượng 88, cùng kích thước). Liên kết với bản gốc qua `src_key` (ví dụ `t8_haru_jump_high_full`).

## Thêm lô mới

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

Trong ảnh lớn của thư viện, **chồng khung xương** được bật mặc định.

## Nguồn

- Lô công việc: ai_series_03 7-8 bài kiểm tra khung xương (2026-12-17, 192 ảnh, 30~95 giây mỗi ảnh)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo)
