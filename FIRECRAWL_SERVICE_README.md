# Firecrawl 웹 크롤링 서비스

Firecrawl API를 사용하여 웹사이트를 크롤링하고 구조화된 데이터로 변환하는 Python 서비스입니다.

## 목차

- [기능](#기능)
- [설치](#설치)
- [설정](#설정)
- [사용법](#사용법)
  - [기본 사용](#기본-사용)
  - [고급 사용](#고급-사용)
- [API 레퍼런스](#api-레퍼런스)
- [예제](#예제)
- [프로젝트 구조](#프로젝트-구조)

## 기능

### 핵심 기능

- **단일 URL 크롤링**: 특정 페이지를 마크다운, HTML 등 다양한 형식으로 크롤링
- **웹사이트 전체 크롤링**: 웹사이트의 여러 페이지를 자동으로 크롤링
- **URL 매핑**: 크롤링 없이 웹사이트의 모든 URL 수집
- **구조화된 데이터 추출**: JSON Schema를 사용하여 특정 데이터 추출
- **파일 저장**: 크롤링 결과를 JSON, Markdown, HTML 형식으로 저장
- **로깅**: 상세한 로그 기록
- **데이터 검증**: URL 및 입력 데이터 유효성 검사

### 주요 특징

- 깔끔한 객체지향 설계
- 타입 힌팅 지원
- 포괄적인 에러 핸들링
- 설정 가능한 옵션
- 확장 가능한 아키텍처

## 설치

### 요구사항

- Python 3.8 이상
- Firecrawl API 키 ([https://firecrawl.dev](https://firecrawl.dev)에서 발급)

### 의존성 설치

```bash
pip install -r requirements.txt
```

## 설정

### 환경변수 설정

1. `.env.example` 파일을 `.env`로 복사:

```bash
cp .env.example .env
```

2. `.env` 파일에 Firecrawl API 키 설정:

```
FIRECRAWL_API_KEY=your-actual-api-key-here
```

### 환경변수 설명

| 변수명 | 설명 | 기본값 |
|--------|------|--------|
| FIRECRAWL_API_KEY | Firecrawl API 키 (필수) | - |
| LOG_LEVEL | 로그 레벨 (DEBUG, INFO, WARNING, ERROR) | INFO |
| LOG_FILE | 로그 파일 경로 | logs/firecrawl.log |
| OUTPUT_DIR | 크롤링 결과 저장 디렉토리 | output |
| DEFAULT_MAX_PAGES | 기본 최대 크롤링 페이지 수 | 10 |
| DEFAULT_MAX_DEPTH | 기본 크롤링 깊이 | 2 |

## 사용법

### 기본 사용

```python
from src.services.firecrawl_service import FirecrawlService

# 서비스 초기화
service = FirecrawlService(api_key='your-api-key')

# 단일 URL 크롤링
result = service.scrape_url(
    url='https://example.com',
    formats=['markdown', 'html'],
    only_main_content=True
)

if result['success']:
    print(f"크롤링 성공!")
    print(f"마크다운: {result['data']['markdown']}")
else:
    print(f"크롤링 실패: {result['error']}")
```

### 웹사이트 전체 크롤링

```python
# 웹사이트 전체 크롤링
crawl_result = service.crawl_website(
    url='https://example.com',
    max_pages=10,
    max_depth=2,
    exclude_paths=['/admin', '/login']
)

if crawl_result['success']:
    pages = crawl_result['data']['data']
    print(f"{len(pages)}개 페이지 크롤링 완료")
```

### URL 매핑

```python
# 웹사이트의 모든 URL 수집
map_result = service.map_website(
    url='https://example.com',
    limit=100,
    include_subdomains=False
)

if map_result['success']:
    urls = map_result['urls']
    print(f"{len(urls)}개 URL 발견")
```

### 구조화된 데이터 추출

```python
# JSON Schema 정의
schema = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "price": {"type": "number"},
        "description": {"type": "string"}
    },
    "required": ["title", "price"]
}

# 데이터 추출
extract_result = service.extract_structured_data(
    urls=['https://example.com/product1', 'https://example.com/product2'],
    schema=schema,
    prompt="Extract product information"
)

if extract_result['success']:
    products = extract_result['data']
    print(f"{len(products)}개 제품 정보 추출 완료")
```

### 파일 저장

```python
from src.utils.file_handler import FileHandler

# 파일 핸들러 초기화
file_handler = FileHandler(output_dir='output')

# JSON으로 저장
file_handler.save_json(result, 'my_crawl_result')

# 마크다운으로 저장
file_handler.save_markdown(result['data']['markdown'], 'my_page')

# 크롤링 결과 일괄 저장
saved_files = file_handler.save_crawl_results(crawl_result, prefix='website')
```

## API 레퍼런스

### FirecrawlService

메인 크롤링 서비스 클래스

#### 메서드

##### `__init__(api_key: Optional[str] = None)`

서비스 초기화

**파라미터:**
- `api_key`: Firecrawl API 키 (환경변수 FIRECRAWL_API_KEY에서 자동으로 가져옴)

##### `scrape_url(url, formats, only_main_content, include_tags, exclude_tags) -> Dict`

단일 URL 크롤링

**파라미터:**
- `url` (str): 크롤링할 URL
- `formats` (List[str]): 반환 형식 (기본값: ['markdown', 'html'])
- `only_main_content` (bool): 메인 컨텐츠만 추출 (기본값: True)
- `include_tags` (List[str]): 포함할 HTML 태그
- `exclude_tags` (List[str]): 제외할 HTML 태그

**반환값:**
```python
{
    'success': bool,
    'url': str,
    'data': dict,  # 크롤링된 데이터
    'scraped_at': str  # ISO 형식 타임스탬프
}
```

##### `crawl_website(url, max_pages, exclude_paths, include_paths, max_depth) -> Dict`

웹사이트 전체 크롤링

**파라미터:**
- `url` (str): 기본 URL
- `max_pages` (int): 최대 페이지 수 (기본값: 10)
- `exclude_paths` (List[str]): 제외할 경로 패턴
- `include_paths` (List[str]): 포함할 경로 패턴
- `max_depth` (int): 크롤링 깊이 (기본값: 2)

##### `map_website(url, search, ignore_sitemap, include_subdomains, limit) -> Dict`

웹사이트 URL 매핑

**파라미터:**
- `url` (str): 웹사이트 URL
- `search` (str): 검색 키워드
- `ignore_sitemap` (bool): sitemap.xml 무시 (기본값: False)
- `include_subdomains` (bool): 서브도메인 포함 (기본값: False)
- `limit` (int): 최대 URL 수 (기본값: 5000)

##### `extract_structured_data(urls, schema, prompt) -> Dict`

구조화된 데이터 추출

**파라미터:**
- `urls` (List[str]): 크롤링할 URL 리스트
- `schema` (Dict): JSON Schema
- `prompt` (str): 추출 프롬프트

### FileHandler

파일 저장 유틸리티 클래스

#### 메서드

- `save_json(data, filename)`: JSON 파일로 저장
- `save_markdown(content, filename)`: 마크다운 파일로 저장
- `save_html(content, filename)`: HTML 파일로 저장
- `save_crawl_results(results, prefix)`: 크롤링 결과 일괄 저장
- `load_json(filename)`: JSON 파일 로드
- `list_files(extension)`: 파일 목록 조회

## 예제

### 기본 예제 실행

```bash
# 환경변수 설정
export FIRECRAWL_API_KEY='your-api-key'

# 기본 사용 예제 실행
python examples/basic_usage.py

# 고급 사용 예제 실행
python examples/advanced_usage.py
```

### 예제 파일

- `examples/basic_usage.py`: 기본 크롤링 기능 예제
- `examples/advanced_usage.py`: 고급 크롤링 및 데이터 처리 예제

## 프로젝트 구조

```
.
├── src/
│   ├── __init__.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── firecrawl_service.py    # 메인 크롤링 서비스
│   ├── models/
│   │   ├── __init__.py
│   │   └── scrape_config.py        # 설정 데이터 모델
│   └── utils/
│       ├── __init__.py
│       ├── logger.py               # 로깅 유틸리티
│       ├── validators.py           # 데이터 검증
│       └── file_handler.py         # 파일 처리
├── examples/
│   ├── basic_usage.py              # 기본 사용 예제
│   └── advanced_usage.py           # 고급 사용 예제
├── output/                         # 크롤링 결과 저장 디렉토리
├── requirements.txt                # Python 의존성
├── .env.example                    # 환경변수 예제
└── FIRECRAWL_SERVICE_README.md    # 본 문서
```

## 주의사항

1. **API 키 보안**: API 키를 코드에 직접 하드코딩하지 마세요. 환경변수를 사용하세요.
2. **Rate Limiting**: Firecrawl API의 rate limit을 확인하고 준수하세요.
3. **robots.txt**: 웹사이트의 robots.txt를 존중하세요.
4. **에러 처리**: 프로덕션 환경에서는 적절한 에러 처리를 구현하세요.

## 라이선스

이 프로젝트는 교육 및 개발 목적으로 제공됩니다.

## 지원

문제가 발생하거나 질문이 있으시면 이슈를 등록해주세요.
