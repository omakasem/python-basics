"""
05_web_scraping.py - 웹 스크래핑 예제

이 파일에서는 Python 웹 스크래핑을 학습합니다:
- requests 라이브러리로 웹 페이지 가져오기
- BeautifulSoup으로 HTML 파싱
- 데이터 추출하기

실행 전 필요한 패키지:
  pip install requests beautifulsoup4
"""

print("=" * 50)
print("🐍 Python 웹 스크래핑 학습")
print("=" * 50)

# 필요한 라이브러리 확인 및 임포트
try:
    import requests
    from bs4 import BeautifulSoup

    print("✓ requests, beautifulsoup4 임포트 성공!")
except ImportError as e:
    print(f"❌ 라이브러리 설치 필요: {e}")
    print("   pip install requests beautifulsoup4")
    print("\n이 예제는 라이브러리 설치 후 실행해주세요.")
    exit(1)

# ========================================
# 1. requests 기본 사용법
# ========================================
print("\n📌 1. requests 기본 사용법")
print("-" * 30)

# 간단한 GET 요청
print("httpbin.org에 GET 요청 보내기:")
try:
    응답 = requests.get("https://httpbin.org/get", timeout=10)
    print(f"  상태 코드: {응답.status_code}")
    print(f"  응답 타입: {type(응답.text).__name__}")
    print(f"  응답 길이: {len(응답.text)} bytes")
except requests.RequestException as e:
    print(f"  요청 실패: {e}")

# 헤더 설정
print("\n사용자 에이전트 설정하기:")
헤더 = {"User-Agent": "Mozilla/5.0 (Python Learning Bot)"}
try:
    응답 = requests.get("https://httpbin.org/headers", headers=헤더, timeout=10)
    데이터 = 응답.json()
    print(f"  서버가 받은 User-Agent: {데이터['headers'].get('User-Agent', 'N/A')}")
except requests.RequestException as e:
    print(f"  요청 실패: {e}")

# ========================================
# 2. HTML 파싱 기초
# ========================================
print("\n📌 2. HTML 파싱 기초")
print("-" * 30)

# 샘플 HTML
샘플_html = """
<!DOCTYPE html>
<html>
<head>
    <title>파이썬 학습 페이지</title>
</head>
<body>
    <h1 id="main-title">Python 웹 스크래핑 튜토리얼</h1>
    <p class="intro">웹 스크래핑을 배워봅시다!</p>
    
    <div class="content">
        <h2>목차</h2>
        <ul id="toc">
            <li><a href="#ch1">1장: requests 사용법</a></li>
            <li><a href="#ch2">2장: BeautifulSoup 기초</a></li>
            <li><a href="#ch3">3장: 실전 스크래핑</a></li>
        </ul>
    </div>
    
    <div class="products">
        <div class="product" data-id="1">
            <span class="name">Python 입문서</span>
            <span class="price">25,000원</span>
        </div>
        <div class="product" data-id="2">
            <span class="name">웹 개발 가이드</span>
            <span class="price">32,000원</span>
        </div>
        <div class="product" data-id="3">
            <span class="name">데이터 분석 교재</span>
            <span class="price">28,000원</span>
        </div>
    </div>
</body>
</html>
"""

# BeautifulSoup 객체 생성
soup = BeautifulSoup(샘플_html, "html.parser")

# 태그로 찾기
print("태그로 찾기:")
제목 = soup.find("h1")
print(f"  h1 태그: {제목.text}")

첫번째_p = soup.find("p")
print(f"  첫 번째 p 태그: {첫번째_p.text}")

# ID로 찾기
print("\nID로 찾기:")
메인_제목 = soup.find(id="main-title")
print(f"  #main-title: {메인_제목.text}")

# 클래스로 찾기
print("\n클래스로 찾기:")
인트로 = soup.find(class_="intro")
print(f"  .intro: {인트로.text}")

# ========================================
# 3. 여러 요소 찾기
# ========================================
print("\n📌 3. 여러 요소 찾기 (find_all)")
print("-" * 30)

# 모든 li 태그 찾기
print("모든 목차 항목:")
목차_항목들 = soup.find_all("li")
for i, 항목 in enumerate(목차_항목들, 1):
    print(f"  {i}. {항목.text}")

# 모든 링크 찾기
print("\n모든 링크:")
링크들 = soup.find_all("a")
for 링크 in 링크들:
    href = 링크.get("href", "없음")
    print(f"  {링크.text} -> {href}")

# CSS 선택자로 찾기
print("\nCSS 선택자 사용 (select):")
상품들 = soup.select(".product")
print(f"  상품 수: {len(상품들)}개")

for 상품 in 상품들:
    상품_id = 상품.get("data-id")
    이름 = 상품.select_one(".name").text
    가격 = 상품.select_one(".price").text
    print(f"  [{상품_id}] {이름}: {가격}")

# ========================================
# 4. 속성 추출하기
# ========================================
print("\n📌 4. 속성 추출하기")
print("-" * 30)

# 특정 속성 가져오기
print("링크의 href 속성:")
for 링크 in soup.find_all("a"):
    print(f"  href: {링크['href']}, text: {링크.text}")

# data 속성
print("\n상품의 data-id 속성:")
for 상품 in soup.select(".product"):
    print(f"  data-id: {상품['data-id']}")

# 모든 속성 확인
print("\n첫 번째 상품의 모든 속성:")
첫_상품 = soup.select_one(".product")
print(f"  {첫_상품.attrs}")

# ========================================
# 5. 실제 웹페이지 스크래핑 예제
# ========================================
print("\n📌 5. 실제 웹페이지 스크래핑 예제")
print("-" * 30)

print("Example.com 스크래핑:")
try:
    응답 = requests.get("https://example.com", timeout=10)
    응답.raise_for_status()  # 에러 시 예외 발생

    soup = BeautifulSoup(응답.text, "html.parser")

    # 제목 추출
    제목 = soup.find("h1")
    if 제목:
        print(f"  페이지 제목: {제목.text}")

    # 모든 단락 추출
    단락들 = soup.find_all("p")
    print(f"  단락 수: {len(단락들)}개")
    for i, 단락 in enumerate(단락들[:2], 1):  # 처음 2개만
        print(f"  단락 {i}: {단락.text[:50]}...")

    # 모든 링크 추출
    링크들 = soup.find_all("a")
    print(f"  링크 수: {len(링크들)}개")
    for 링크 in 링크들:
        print(f"    - {링크.text}: {링크.get('href', 'N/A')}")

except requests.RequestException as e:
    print(f"  요청 실패: {e}")

# ========================================
# 6. 스크래핑 유틸리티 함수
# ========================================
print("\n📌 6. 스크래핑 유틸리티 함수")
print("-" * 30)


def 웹페이지_가져오기(url, timeout=10):
    """안전하게 웹페이지를 가져오는 함수"""
    헤더 = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    try:
        응답 = requests.get(url, headers=헤더, timeout=timeout)
        응답.raise_for_status()
        return BeautifulSoup(응답.text, "html.parser")
    except requests.RequestException as e:
        print(f"  ❌ 요청 실패 ({url}): {e}")
        return None


def 텍스트_정제(텍스트):
    """텍스트에서 불필요한 공백 제거"""
    if 텍스트:
        return " ".join(텍스트.split())
    return ""


def 안전하게_추출(요소, 선택자, 기본값="N/A"):
    """선택자로 안전하게 텍스트 추출"""
    찾은_요소 = 요소.select_one(선택자) if 요소 else None
    if 찾은_요소:
        return 텍스트_정제(찾은_요소.text)
    return 기본값


# 유틸리티 함수 테스트
print("유틸리티 함수 테스트:")
soup = 웹페이지_가져오기("https://example.com")
if soup:
    제목 = 안전하게_추출(soup, "h1")
    print(f"  제목: {제목}")

    없는_요소 = 안전하게_추출(soup, ".not-exists")
    print(f"  없는 요소: {없는_요소}")

# ========================================
# 7. 스크래핑 에티켓
# ========================================
print("\n📌 7. 스크래핑 에티켓 (중요!)")
print("-" * 30)

에티켓 = """
웹 스크래핑 시 지켜야 할 에티켓:

1. ⏱️  요청 간격 두기
   - time.sleep(1)  # 1초 대기
   - 서버에 부담을 주지 않도록!

2. 🤖 robots.txt 확인
   - https://example.com/robots.txt
   - 허용/금지 경로 확인

3. 📋 이용약관 확인
   - 스크래핑 금지 여부 확인
   - 법적 문제 예방

4. 🎭 User-Agent 설정
   - 봇임을 명시하거나
   - 적절한 브라우저 UA 사용

5. 💾 캐싱 활용
   - 같은 페이지 반복 요청 금지
   - 로컬에 저장 후 분석

6. ⚠️ 에러 처리
   - try-except 필수
   - 타임아웃 설정
"""

print(에티켓)

# 요청 간격 예시
import time

print("요청 간격 예시 (실제로는 실행하지 않음):")
print("""
urls = ["url1", "url2", "url3"]
for url in urls:
    응답 = requests.get(url)
    # 데이터 처리...
    time.sleep(1)  # 1초 대기 후 다음 요청
""")

# ========================================
# 마무리
# ========================================
print("\n" + "=" * 50)
print("✅ 웹 스크래핑 학습 완료!")
print("=" * 50)

print("""
🎉 축하합니다! Python 기초 과정을 모두 완료했습니다!

학습한 내용:
  01. 변수와 자료형
  02. 조건문과 반복문  
  03. 함수 정의
  04. 파일 처리
  05. 웹 스크래핑

다음 단계:
  - 실전 프로젝트 진행
  - Django/Flask 웹 개발
  - 데이터 분석 (pandas, numpy)
  - 머신러닝 입문

화이팅! 🚀
""")
