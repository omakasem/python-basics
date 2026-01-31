"""
04_file_handling.py - 파일 처리 예제

이 파일에서는 Python 파일 처리를 학습합니다:
- 파일 읽기/쓰기
- with 문 사용
- JSON 파일 처리
- 파일 모드 (r, w, a)
"""

import json
import os

print("=" * 50)
print("🐍 Python 파일 처리 학습")
print("=" * 50)

# 예제 파일들을 저장할 디렉토리
예제_디렉토리 = "temp_examples"
if not os.path.exists(예제_디렉토리):
    os.makedirs(예제_디렉토리)

# ========================================
# 1. 기본 파일 쓰기
# ========================================
print("\n📌 1. 기본 파일 쓰기")
print("-" * 30)

# 파일 경로
텍스트_파일 = os.path.join(예제_디렉토리, "hello.txt")

# 방법 1: open/close (권장하지 않음)
print("방법 1: open/close 사용")
파일 = open(텍스트_파일, "w", encoding="utf-8")
파일.write("안녕하세요!\n")
파일.write("Python 파일 처리 예제입니다.\n")
파일.close()
print(f"  ✓ {텍스트_파일} 파일 생성 완료")

# 방법 2: with 문 (권장!)
print("\n방법 2: with 문 사용 (권장)")
with open(텍스트_파일, "w", encoding="utf-8") as 파일:
    파일.write("안녕하세요!\n")
    파일.write("with 문을 사용하면 파일이 자동으로 닫힙니다.\n")
    파일.write("예외가 발생해도 안전합니다.\n")
print(f"  ✓ {텍스트_파일} 파일 덮어쓰기 완료")

# ========================================
# 2. 파일 읽기
# ========================================
print("\n📌 2. 파일 읽기")
print("-" * 30)

# 전체 내용 읽기
print("전체 내용 읽기 (read):")
with open(텍스트_파일, "r", encoding="utf-8") as 파일:
    내용 = 파일.read()
    print(f"---파일 내용---\n{내용}---끝---")

# 한 줄씩 읽기
print("\n한 줄씩 읽기 (readline):")
with open(텍스트_파일, "r", encoding="utf-8") as 파일:
    줄번호 = 1
    while True:
        줄 = 파일.readline()
        if not 줄:
            break
        print(f"  {줄번호}줄: {줄.strip()}")
        줄번호 += 1

# 모든 줄을 리스트로 읽기
print("\n모든 줄을 리스트로 (readlines):")
with open(텍스트_파일, "r", encoding="utf-8") as 파일:
    줄들 = 파일.readlines()
    print(f"  총 {len(줄들)}줄")
    for i, 줄 in enumerate(줄들, 1):
        print(f"  {i}: {줄.strip()}")

# for 문으로 순회 (메모리 효율적)
print("\nfor 문으로 순회 (가장 효율적):")
with open(텍스트_파일, "r", encoding="utf-8") as 파일:
    for 줄번호, 줄 in enumerate(파일, 1):
        print(f"  {줄번호}줄: {줄.strip()}")

# ========================================
# 3. 파일 추가 쓰기 (append)
# ========================================
print("\n📌 3. 파일 추가 쓰기 (append)")
print("-" * 30)

with open(텍스트_파일, "a", encoding="utf-8") as 파일:
    파일.write("이 줄은 추가된 내용입니다.\n")
    파일.write("append 모드는 기존 내용을 유지합니다.\n")

print(f"  ✓ {텍스트_파일}에 내용 추가 완료")

# 추가된 내용 확인
print("\n추가 후 파일 내용:")
with open(텍스트_파일, "r", encoding="utf-8") as 파일:
    print(파일.read())

# ========================================
# 4. JSON 파일 처리
# ========================================
print("\n📌 4. JSON 파일 처리")
print("-" * 30)

# JSON 파일 경로
json_파일 = os.path.join(예제_디렉토리, "data.json")

# 저장할 데이터
학생_데이터 = {
    "학교": "파이썬고등학교",
    "학년": 2,
    "학생들": [
        {"이름": "김철수", "점수": 95, "과목": ["수학", "영어"]},
        {"이름": "이영희", "점수": 88, "과목": ["국어", "과학"]},
        {"이름": "박민수", "점수": 92, "과목": ["수학", "과학"]},
    ],
}

# JSON 파일 쓰기
print("JSON 파일 쓰기:")
with open(json_파일, "w", encoding="utf-8") as 파일:
    json.dump(학생_데이터, 파일, ensure_ascii=False, indent=2)
print(f"  ✓ {json_파일} 생성 완료")

# JSON 파일 읽기
print("\nJSON 파일 읽기:")
with open(json_파일, "r", encoding="utf-8") as 파일:
    불러온_데이터 = json.load(파일)

print(f"  학교: {불러온_데이터['학교']}")
print(f"  학년: {불러온_데이터['학년']}")
print("  학생 목록:")
for 학생 in 불러온_데이터["학생들"]:
    print(f"    - {학생['이름']}: {학생['점수']}점 ({', '.join(학생['과목'])})")

# JSON 문자열 변환
print("\nJSON 문자열 변환:")
딕셔너리 = {"이름": "테스트", "값": 123}
json_문자열 = json.dumps(딕셔너리, ensure_ascii=False)
print(f"  딕셔너리 -> JSON: {json_문자열}")

다시_딕셔너리 = json.loads(json_문자열)
print(f"  JSON -> 딕셔너리: {다시_딕셔너리}")

# ========================================
# 5. 파일/디렉토리 관리
# ========================================
print("\n📌 5. 파일/디렉토리 관리")
print("-" * 30)

# 현재 디렉토리 확인
print(f"현재 작업 디렉토리: {os.getcwd()}")

# 디렉토리 내용 확인
print(f"\n{예제_디렉토리} 폴더 내용:")
for 파일명 in os.listdir(예제_디렉토리):
    파일_경로 = os.path.join(예제_디렉토리, 파일명)
    크기 = os.path.getsize(파일_경로)
    print(f"  {파일명} ({크기} bytes)")

# 파일 존재 여부 확인
print("\n파일 존재 여부 확인:")
print(f"  {텍스트_파일} 존재: {os.path.exists(텍스트_파일)}")
print(f"  없는파일.txt 존재: {os.path.exists('없는파일.txt')}")

# 경로 분리
print("\n경로 분리:")
경로 = "/home/user/documents/report.pdf"
디렉토리, 파일명 = os.path.split(경로)
이름, 확장자 = os.path.splitext(파일명)
print(f"  전체 경로: {경로}")
print(f"  디렉토리: {디렉토리}")
print(f"  파일명: {파일명}")
print(f"  이름: {이름}, 확장자: {확장자}")

# ========================================
# 6. 실전 예제: 로그 파일 처리
# ========================================
print("\n📌 6. 실전 예제: 로그 파일 처리")
print("-" * 30)

로그_파일 = os.path.join(예제_디렉토리, "app.log")

# 로그 데이터 생성
로그_항목들 = [
    "[2024-01-15 10:30:00] INFO: 애플리케이션 시작",
    "[2024-01-15 10:30:05] INFO: 데이터베이스 연결 성공",
    "[2024-01-15 10:30:10] WARNING: 캐시 미스 발생",
    "[2024-01-15 10:30:15] ERROR: 파일을 찾을 수 없음",
    "[2024-01-15 10:30:20] INFO: 사용자 로그인: user123",
    "[2024-01-15 10:30:25] ERROR: 네트워크 타임아웃",
    "[2024-01-15 10:30:30] INFO: 애플리케이션 종료",
]

# 로그 파일 쓰기
with open(로그_파일, "w", encoding="utf-8") as 파일:
    for 로그 in 로그_항목들:
        파일.write(로그 + "\n")

print(f"  ✓ {로그_파일} 생성 완료")


# 로그 분석 함수
def 로그_분석(파일_경로):
    """로그 파일을 분석하여 레벨별 카운트 반환"""
    레벨_카운트 = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    에러_메시지들 = []

    with open(파일_경로, "r", encoding="utf-8") as 파일:
        for 줄 in 파일:
            if "INFO:" in 줄:
                레벨_카운트["INFO"] += 1
            elif "WARNING:" in 줄:
                레벨_카운트["WARNING"] += 1
            elif "ERROR:" in 줄:
                레벨_카운트["ERROR"] += 1
                에러_메시지들.append(줄.strip())

    return 레벨_카운트, 에러_메시지들


# 로그 분석 실행
카운트, 에러들 = 로그_분석(로그_파일)

print("\n로그 분석 결과:")
for 레벨, 개수 in 카운트.items():
    print(f"  {레벨}: {개수}개")

print("\n발견된 에러:")
for 에러 in 에러들:
    print(f"  🔴 {에러}")

# ========================================
# 7. 정리: 임시 파일 삭제
# ========================================
print("\n📌 7. 정리: 임시 파일 삭제")
print("-" * 30)

# 임시 파일들 삭제
for 파일명 in os.listdir(예제_디렉토리):
    파일_경로 = os.path.join(예제_디렉토리, 파일명)
    os.remove(파일_경로)
    print(f"  ✓ {파일명} 삭제됨")

# 임시 디렉토리 삭제
os.rmdir(예제_디렉토리)
print(f"  ✓ {예제_디렉토리} 폴더 삭제됨")

# ========================================
# 마무리
# ========================================
print("\n" + "=" * 50)
print("✅ 파일 처리 학습 완료!")
print("다음 단계: 05_web_scraping.py (웹 스크래핑)")
print("=" * 50)
