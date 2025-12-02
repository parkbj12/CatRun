# 🐱 CatRun

크롬 공룡 게임에서 영감을 받은 Python Tkinter 기반의 무한 러닝 게임입니다.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![PIL](https://img.shields.io/badge/Image-Pillow-yellow)

## 🎮 게임 소개

귀여운 고양이를 조작하여 장애물을 피하며 최대한 오래 생존하세요!
시간이 지날수록 게임 속도가 빨라지고 장애물 출현 빈도가 증가합니다.

## 📋 요구 사항

- Python 3.x
- Pillow (PIL)

## 🚀 설치 방법

### 1. 저장소 클론 또는 다운로드

```bash
git clone <repository-url>
cd dino
```

### 2. 가상환경 생성 (권장)

```bash
python -m venv venv
```

### 3. 가상환경 활성화

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.\venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. 필요한 패키지 설치

```bash
pip install Pillow
```

## ▶️ 실행 방법

```bash
python te.py
```

## 🎯 조작법

| 키 | 동작 |
|---|---|
| `Space` | 점프 |
| `↓` (아래 방향키) | 숙이기 |
| `R` | 재시작 |

버튼을 클릭해서도 조작할 수 있습니다.

## 🎨 게임 특징

- **다크 테마 UI**: 눈이 편한 어두운 색상 테마
- **난이도 상승**: 점수가 올라갈수록 속도 증가
- **숙이기 기능**: 높은 장애물을 피할 수 있음
- **즉시 재시작**: R 키로 빠른 재시작

## 📁 파일 구조

```
dino/
├── te.py              # 메인 게임 파일
├── dino.png           # 고양이 기본 이미지
├── dino_duck.png      # 고양이 숙이기 이미지
├── obstacle.png       # 장애물 이미지
├── venv/              # Python 가상환경
└── README.md          # 프로젝트 설명서
```

## 🛠️ 기술 스택

- **Python 3**: 메인 프로그래밍 언어
- **Tkinter**: GUI 프레임워크
- **Pillow (PIL)**: 이미지 처리 라이브러리

## 📝 라이선스

이 프로젝트는 자유롭게 사용하실 수 있습니다.

---

Made with ❤️ and 🐱

