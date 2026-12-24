# 포즈 ID 체계

그림 한 장의 ID는 `식구-포즈ID-카메라ID-컷` 꼴입니다. 예: `haru-P04-C2-A` = 하루 · 점프 · 내려다봄 · 컷 A.
같은 조합을 여러 장 뽑았으면 끝에 `-v2`, `-v3`가 붙습니다.

파일 이름은 `images/<식구>/<포즈ID>_<포즈>__<카메라ID>_<카메라>__<컷>.webp`입니다.
예: `images/haru/P04_jump__C2_high__A.webp` (작은 그림은 같은 이름으로 `thumb/` 안에).

## 식구

| 키 | 이름 | 참고 그림 |
|---|---|---|
| `haru` | 하루 | `refs/haru_face.png` |
| `sia` | 시아 | `refs/sia_face.png` |
| `moa` | 모아 | `refs/moa_face.png` |
| `teacher` | 작화선생 | `refs/teacher_face.png` |

## 포즈 (P)

| ID | 키 | 이름 | 프롬프트 문장 |
|---|---|---|---|
| P01 | `stand` | 서 있기 | Pose: she is standing straight and relaxed, arms at her sides. |
| P02 | `walk` | 걷기 | Pose: she is walking forward in mid-stride. |
| P03 | `sit` | 의자에 앉기 | Pose: she is sitting on a simple stool, hands on her knees. |
| P04 | `jump` | 점프 | Pose: she is jumping in the air with both arms raised, knees bent. |
| P05 | `lean` | 벽에 기대기 | Pose: she is leaning her back against a wall, arms crossed. |
| P06 | `squat` | 쪼그려 앉기 | Pose: she is crouching down low, balancing on the balls of her feet. |

## 카메라 (C)

| ID | 키 | 이름 | 프롬프트 문장 | 실제 결과 |
|---|---|---|---|---|
| C1 | `eye` | 눈높이 | Camera at eye level, straight on. | 요청대로 |
| C2 | `high` | 내려다봄 | Camera high above, looking down at her at a steep angle. | 요청대로 |
| C3 | `low` | 올려다봄 | Camera low near the floor, looking up at her. | 요청대로 |
| C4 | `vlow` | 바닥에서 | Camera on the floor right at her feet, looking steeply up at her (extreme worm's-eye view). | C3보다 조금 더 낮은 정도. 극단적인 앙각은 나오지 않음 |

## 컷 (A·B)

| 컷 | 키 | 프롬프트 문장 | 실제 결과 |
|---|---|---|---|
| A | `full` | Framing: her whole body from head to shoes is inside the image. | 요청대로 전신 |
| B | `crop` | Framing: the top edge cuts her off at the shoulders, so her face and head are outside the image; … | **대부분 반영되지 않음.** 96장 중 2장(`sia-P02-C4-B`, `teacher-P02-C4-B`)만 얼굴이 화면 밖으로 나갔고, 94장은 얼굴까지 나온 전신. 나머지는 같은 포즈 · 카메라의 다른 시드 한 장으로 쓴다 |

컷 B처럼 "얼굴을 화면 밖으로 빼라"는 지시는 로컬 Qwen-Image 2.1이 거의 따르지 않았습니다(아주 낮은 앵글 C4에서만 2장 성공). 목 아래 그림이 꼭 필요하면 전신 그림을 잘라 쓰는 편이 빠릅니다.

## 모든 그림에 공통으로 들어간 문장

- 배경: 밝은 연구실 복도, 연회색 바닥, 흰 벽. 포스터·화면·표지판 없음
- 화풍: 깔끔한 현대 애니메이션 일러스트, 부드러운 셀 음영, 가는 선
- 성인 비율(약 7등신), 방송 수준 수위, 교복 없음, 글자·숫자·로고 없음
- 크기: 요청 1024×1536(2:3) → 실제 출력 832×1216

## 판정 (뼈대 검사)

`tools/pose_extract.py`로 뽑은 뼈대(관절 17점)를 `lab_check.py pose`로 검사한 결과입니다. 원본은 `data/pose_check.csv`, 그림마다 `library.json`의 `check`·`check_note`에 붙어 있습니다.

| 판정 | 장수 | 뜻 |
|---|---|---|
| 통과 | 159 | 성인 비율(약 6두신 이상)이거나, 무릎이 굽은 자세라 비율 판정을 건너뜀 |
| 사람 확인 | 27 | 비율이 경계(5~6두신)이거나 앵글이 아주 낮아 사람이 눈으로 봐야 함 |
| 다시 뽑기 | 6 | 비율이 아이처럼(5두신 이하) 잡힘 — `haru-P05-C2-B`, `moa-P05-C2-B`, `teacher-P01-C2-B`, `teacher-P03-C1-B`, `teacher-P05-C2-A`, `teacher-P05-C2-B` |

다시 뽑기 6장 중 5장이 C2(내려다봄)입니다. 위에서 내려다보면 원근 때문에 머리가 크게 잡혀 두신 수가 작게 나오므로, 그림이 실제로 어려 보이는지는 눈으로 한 번 더 보는 편이 좋습니다.
