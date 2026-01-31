# 🐍 Python 기초 학습 예제

Omakasem 커리큘럼을 위한 Python 기초 학습 예제 모음입니다.

## 📚 커리큘럼 구조

### Epic 0: 개발 환경 설정

- Python 설치
- 가상환경 생성 (`python -m venv venv`)

### Epic 1: 기본 문법 학습

- **변수와 자료형** → `examples/01_variables.py`
- **조건문과 반복문** → `examples/02_control_flow.py`
- **함수 정의** → `examples/03_functions.py`

### Epic 2: 실전 프로젝트

- **파일 처리** → `examples/04_file_handling.py`
- **웹 스크래핑** → `examples/05_web_scraping.py`

## 🚀 시작하기

### 1. 저장소 클론

```bash
git clone https://github.com/omakasem/python-basics.git
cd python-basics
```

### 2. 가상환경 설정

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# 또는
venv\Scripts\activate  # Windows
```

### 3. 의존성 설치

```bash
pip install -r requirements.txt
```

### 4. 예제 실행

```bash
python examples/01_variables.py
python examples/02_control_flow.py
# ... 순서대로 실행
```

## 📁 파일 구조

```
python-basics/
├── README.md
├── requirements.txt
└── examples/
    ├── 01_variables.py      # 변수와 자료형
    ├── 02_control_flow.py   # 조건문과 반복문
    ├── 03_functions.py      # 함수 정의
    ├── 04_file_handling.py  # 파일 처리
    └── 05_web_scraping.py   # 웹 스크래핑
```

## 📖 각 예제 설명

| 파일                  | 주제            | 학습 내용                      |
| --------------------- | --------------- | ------------------------------ |
| `01_variables.py`     | 변수와 자료형   | 숫자, 문자열, 리스트, 딕셔너리 |
| `02_control_flow.py`  | 조건문과 반복문 | if/else, for, while            |
| `03_functions.py`     | 함수 정의       | def, 매개변수, 반환값          |
| `04_file_handling.py` | 파일 처리       | 읽기, 쓰기, JSON 처리          |
| `05_web_scraping.py`  | 웹 스크래핑     | requests, BeautifulSoup        |

## 📝 라이선스

MIT License - 자유롭게 학습에 활용하세요!
