# X30 Card News Design System v2
## Pinterest 카드뉴스 템플릿 3종 분석 기반 — 인스타그램 4:5 (1080×1350px)

> 수집 방법: Claude in Chrome → Pinterest "인스타그램 카드뉴스 템플릿" 검색 캡처 (2026-06-13)  
> 추출 원칙: 3개 레퍼런스의 공통 패턴 → 통합 수치화. HTML/CSS 즉시 적용 가능한 값만.

---

## 레퍼런스 요약

| ID | 스타일 | 키 특징 | 차용 포인트 |
|---|---|---|---|
| **Ref.A** | 흑백 그리드 템플릿 | 고대비 흑/백, 두꺼운 세리프 제목, 격자형 카드 배열, 번호 배지 좌상단 | 번호 배지 위치·크기, 제목 세리프 + 본문 산세리프 혼용 규칙 |
| **Ref.B** | 초록 커뮤니티 카드뉴스 | 풀블리드 사진, 섹션마다 배경색 전환, 말풍선형 강조 문구, 둥근 CTA 버튼 | 섹션 배경 전환 패턴, CTA 버튼 radius 100px, 라벨 태그 스타일 |
| **Ref.C** | 베이지 에디토리얼 (JOSEPH) | 미니멀 크림·테라코타, 영문 헤드라인 large, 여백 극대화, 사진 풀블리드 | 크림 배경, 테라코타 포인트, 넓은 마진(80px), 에디토리얼 톤 |

---

## 1. 컬러 시스템

### 팔레트 (Ref.A·B·C 교차 추출 + X30 브랜드 통합)

| 토큰명 | HEX | 추출 근거 | 용도 |
|---|---|---|---|
| `--color-ink` | `#1A1A1A` | Ref.A 검정 배경·텍스트 | 커버 배경, 강조 텍스트 |
| `--color-chalk` | `#F4F2EE` | Ref.A·C 화이트 카드 배경 | 기본 슬라이드 배경 |
| `--color-terra` | `#C17F5A` | Ref.C 테라코타 포인트 | 번호 배지, 강조 컬러 |
| `--color-terra-light` | `#E8C9AF` | Ref.C 테라코타 희석 | 배지 배경, 보조 컬러 |
| `--color-sage` | `#5B8C72` | Ref.B 초록 배경 | 섹션 구분 배경 |
| `--color-sage-light` | `#C3DDD0` | Ref.B 초록 희석 | 라벨 태그 배경 |
| `--color-cream` | `#FAF6F0` | Ref.C 크림 베이스 | 본문 슬라이드 배경 |
| `--color-stone` | `#8C8070` | Ref.C 중간 그레이-브라운 | 보조 텍스트, 구분선 |
| `--color-white` | `#FFFFFF` | 전체 공통 | 배지 텍스트, 아이콘 |

### CSS 변수 선언
```css
:root {
  --color-ink:         #1A1A1A;
  --color-chalk:       #F4F2EE;
  --color-terra:       #C17F5A;
  --color-terra-light: #E8C9AF;
  --color-sage:        #5B8C72;
  --color-sage-light:  #C3DDD0;
  --color-cream:       #FAF6F0;
  --color-stone:       #8C8070;
  --color-white:       #FFFFFF;
}
```

### 슬라이드별 배경 배정
| 슬라이드 | 배경 | 근거 |
|---|---|---|
| Cover (1) | `--color-ink` | Ref.A 고대비 임팩트 커버 |
| Body ×N | `--color-cream` | Ref.C 미니멀 에디토리얼 |
| 강조 섹션 | `--color-sage` or `--color-terra` | Ref.B 섹션 배경 전환 |
| CTA | `--color-terra` | Ref.B CTA 컬러 블록 |

---

## 2. 타이포그래피

### 기준: 1080px 너비 캔버스

| 역할 | 크기 | 자간 | 행간 | 굵기 | 폰트 | 근거 |
|---|---|---|---|---|---|---|
| Display (커버 제목) | `88px` | `-0.03em` | `0.95` | `700` | Playfair Display | Ref.A 세리프 임팩트 제목 |
| Heading (슬라이드 제목) | `56px` | `-0.02em` | `1.1` | `700` | Playfair Display | Ref.C 에디토리얼 헤드 |
| Subheading | `32px` | `0` | `1.3` | `600` | Inter | Ref.B 섹션 라벨 |
| Body | `26px` | `0.01em` | `1.65` | `400` | Inter | Ref.B·C 본문 텍스트 |
| Caption | `20px` | `0.03em` | `1.5` | `400` | Inter | Ref.A·C 출처·핸들 |
| Badge | `22px` | `0.02em` | `1` | `700` | Inter | Ref.A 번호 배지 |
| CTA Label | `28px` | `-0.01em` | `1` | `700` | Inter | Ref.B CTA 버튼 |

### 폰트 스택
```css
--font-display: 'Playfair Display', 'Noto Serif KR', Georgia, serif;
--font-sans: 'Inter', 'Pretendard', 'Apple SD Gothic Neo', sans-serif;
```

**혼용 규칙 (Ref.A 패턴):**
- 제목(Display/Heading): `--font-display` 세리프
- 나머지 전부: `--font-sans` 산세리프

---

## 3. 레이아웃 (1080×1350px, 4:5)

### 그리드 (Ref.A·C 실측)
```
캔버스:        1080 × 1350px
사이드 마진:   80px (좌우 각각)
상하 마진:     80px
콘텐츠 너비:   920px  (1080 - 80×2)
콘텐츠 높이:   1190px (1350 - 80×2)
컬럼:          2컬럼 (각 440px, 거터 40px)
요소 간 gap:   40px (기본) / 60px (섹션 간)
```

### 이미지 존 높이 (Ref.A·B·C 실측)
| 슬라이드 유형 | 이미지 높이 | 비고 |
|---|---|---|
| 커버 (풀블리드) | `1350px` | 전체 배경 이미지 |
| 본문 (상단 이미지) | `520px` | border-radius 0 (엣지 to 엣지) |
| 본문 (인라인 이미지) | `380px` | border-radius 16px |
| 썸네일 그리드 (2×2) | 각 `200px` | gap 8px, Ref.A 패턴 |

### CSS 슬라이드 프레임
```css
.slide {
  width: 1080px;
  height: 1350px;
  padding: 80px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  position: relative;
  overflow: hidden;
  font-family: var(--font-sans);
}

.slide--cover {
  padding: 0;   /* 풀블리드 이미지 + 텍스트 오버레이 */
  background: var(--color-ink);
}

.slide--body {
  background: var(--color-cream);
  gap: 40px;
}

.slide--cta {
  background: var(--color-terra);
  gap: 48px;
}
```

---

## 4. 반복 컴포넌트

### 4-1. 번호 배지 (Ref.A 좌상단 배치)
```css
.badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: var(--color-terra);
  color: var(--color-white);
  font-family: var(--font-sans);
  font-size: 22px;
  font-weight: 700;
  letter-spacing: 0.02em;
  flex-shrink: 0;
}
/* 커버 슬라이드에서는 display: none */
/* 배치: 슬라이드 최상단 row의 첫 번째 요소 */
```

### 4-2. 섹션 라벨 태그 (Ref.B 패턴)
```css
.label-tag {
  display: inline-block;
  padding: 8px 20px;
  border-radius: 100px;
  background: var(--color-sage-light);
  color: var(--color-sage);
  font-family: var(--font-sans);
  font-size: 20px;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.label-tag--terra {
  background: var(--color-terra-light);
  color: var(--color-terra);
}
.label-tag--ink {
  background: rgba(26,26,26,0.08);
  color: var(--color-ink);
}
```

### 4-3. 구분선 (Ref.A·C 공통)
```css
.divider {
  width: 40px;
  height: 2px;
  background: var(--color-terra);
  border-radius: 1px;
  /* 제목-본문 사이 margin: 32px 0 */
}
.divider--light {
  background: rgba(255,255,255,0.35);
}
```

### 4-4. CTA 버튼 (Ref.B 패턴)
```css
.cta-btn {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 22px 44px;
  border-radius: 100px;
  background: var(--color-white);
  color: var(--color-terra);
  font-family: var(--font-sans);
  font-size: 28px;
  font-weight: 700;
  letter-spacing: -0.01em;
  text-decoration: none;
  width: fit-content;
}
.cta-btn::after {
  content: '→';
}
/* CTA 슬라이드에서: 배경 white, 텍스트 terra */
/* 본문 슬라이드에서: 배경 terra, 텍스트 white */
```

### 4-5. 계정 핸들 (전 슬라이드 하단)
```css
.handle {
  font-family: var(--font-sans);
  font-size: 20px;
  font-weight: 400;
  color: var(--color-stone);
  letter-spacing: 0.03em;
  margin-top: auto; /* 항상 슬라이드 최하단 */
}
.handle--light {
  color: rgba(255,255,255,0.45);
}
/* 내용: "@x30.korea" */
```

### 4-6. 이미지 컨테이너
```css
/* 엣지-to-엣지 (Ref.B 패턴) */
.img-full {
  width: calc(100% + 160px);  /* padding 80px 상쇄 */
  margin-left: -80px;
  height: 520px;
  object-fit: cover;
  object-position: center;
  flex-shrink: 0;
}

/* 인라인 (Ref.C 패턴) */
.img-inline {
  width: 100%;
  height: 380px;
  border-radius: 16px;
  object-fit: cover;
  flex-shrink: 0;
}

/* 2×2 그리드 (Ref.A 패턴) */
.img-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  width: 100%;
}
.img-grid img {
  height: 200px;
  object-fit: cover;
  border-radius: 8px;
}
```

### 4-7. 정보 칩 (날짜·장소·입장료)
```css
.info-chip {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 20px;
  border-radius: 10px;
  background: rgba(26,26,26,0.06);
  font-family: var(--font-sans);
  font-size: 20px;
  font-weight: 500;
  color: var(--color-stone);
}
.info-chips {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}
```

---

## 5. 슬라이드별 스펙 요약

| 슬라이드 | 배경 | 배지 | 이미지 패턴 | 제목 크기 | 핸들 색 |
|---|---|---|---|---|---|
| Cover (1) | `ink` | 없음 | 풀블리드 오버레이 | `88px` Display | light |
| Body ×N | `cream` | terra 배지 | img-full or img-inline | `56px` Heading | stone |
| 강조 Body | `sage` | white 배지 | img-inline | `56px` Heading | light |
| CTA | `terra` | 없음 | 없음 | `56px` Heading | light |

---

## 6. 톤 & 무드

| 속성 | 값 | 레퍼런스 근거 |
|---|---|---|
| 전반 무드 | Editorial minimalism — 여백이 말한다 | Ref.C JOSEPH 에디토리얼 |
| 이미지 처리 | 풀블리드 우선, 인라인 시 radius 16px | Ref.B·C 혼용 |
| 텍스트 줄 수 | Body 최대 3줄, Heading 1–2줄 | Ref.A·C 공통 |
| 배경 전환 | 슬라이드마다 배경색 다르게 — 시리즈 리듬감 | Ref.B 섹션 컬러 전환 |
| 아이콘/이모지 | 슬라이드당 최대 1개 인라인 | ESL 톤 원칙 |
| 버튼 | 항상 radius 100px, 두꺼운 weight | Ref.B CTA 패턴 |
| 모서리 | 이미지 inline: 16px / 배지: 50% / 태그: 100px | Ref.A·B·C 공통 패턴 |

---

## 7. 레퍼런스별 차용 포인트 (한 줄)

| 레퍼런스 | 차용 포인트 |
|---|---|
| **Ref.A** 흑백 그리드 | 번호 배지(좌상단, 60×60px 원형) + 세리프/산세리프 혼용 위계 + 2×2 이미지 그리드 패턴 |
| **Ref.B** 초록 커뮤니티 카드뉴스 | 섹션마다 배경색 전환 + radius 100px CTA 버튼 + 라벨 태그 + 이미지 풀블리드(엣지-to-엣지) |
| **Ref.C** 베이지 에디토리얼 | 크림(`#FAF6F0`) + 테라코타(`#C17F5A`) 팔레트 + 마진 80px + 영문 Display 세리프 88px + 극소 텍스트 원칙 |
