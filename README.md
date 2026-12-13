# 수학 지도 — 여덟 갈래와 그 사이의 다리

ahnboat.xyz **랙 05(경제·수학·최적화) · 수학**의 입구 페이지입니다. 수학을 기초·논리, 대수, 정수론, 기하·위상, 해석학, 이산수학, 확률·통계, **최적화**의 여덟 갈래로 묶어 하나의 연결망 지도로 보여 주고, 갈래마다 연구실 해설로 바로 안내합니다.

사이트: https://adminmrobo.github.io/math_map_lab/

## 구성

| 자리 | 내용 |
|---|---|
| ① 여덟 갈래 | 점을 누르면 대표 질문·안의 과목·학교에서 만난 곳·AI에서의 쓰임·연구실 해설 링크 |
| ② 다리 | 대수적 위상수학, 해석적 정수론, 측도론적 확률 — 고른 다리가 지도에서 강조됨 |
| ③ 최적화 | 여덟 번째 갈래를 더한 이유, f(x) = (x − 3)² + 1에서 보폭을 바꿔 한 걸음씩 내려가기 |
| AI 판단 코너 | "수학은 정확히 일곱 분야" 같은 AI의 정리를 근거로 확인하기 |
| 대결 | 연구 카드 다섯 장은 몇 갈래에 걸칠까 — 초파리 연구원 vs 주판봇 |
| 정리·지식 색인·꾸러미 | 여덟 갈래 표, 다음에 채울 빈 곳(기초·논리), #kg·#export |

## 만들기

```
node build/build.js          # build/p0.src.html → index.html (지식 색인·꾸러미 포함)
python3 code/check_numbers.py   # 페이지 숫자 검산
```

## 출처

- matharium, 인포그래픽 「A map of mathematics — Seven families and the subjects inside them」(사용자 제공 이미지). 갈래 목록과 문구를 참고했고 그림은 쓰지 않았습니다.
- MSC2020, https://msc2020.org/ — 최상위 분류 63개, 49번·90번 분류.

표지는 지금 임시 그림입니다. 픽셀아트 표지 지시문은 `COVER_PROMPTS_math_map_lab.md`에 있습니다.

글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.
