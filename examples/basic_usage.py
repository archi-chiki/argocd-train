"""
Firecrawl 서비스 기본 사용 예제
"""

import os
import sys

# 프로젝트 루트를 Python 경로에 추가
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.services.firecrawl_service import FirecrawlService
from src.utils.logger import setup_logger
from src.utils.file_handler import FileHandler


def main():
    # 로거 설정
    logger = setup_logger('firecrawl_example', level='INFO')

    # Firecrawl API 키 설정 (환경변수에서 가져오거나 직접 입력)
    # export FIRECRAWL_API_KEY='your-api-key-here'
    api_key = os.getenv('FIRECRAWL_API_KEY')

    if not api_key:
        logger.error("FIRECRAWL_API_KEY 환경변수를 설정해주세요.")
        return

    # Firecrawl 서비스 초기화
    service = FirecrawlService(api_key=api_key)

    # 파일 핸들러 초기화
    file_handler = FileHandler(output_dir='output')

    # 예제 1: 단일 URL 크롤링
    logger.info("=== 예제 1: 단일 URL 크롤링 ===")
    url = "https://example.com"
    result = service.scrape_url(
        url=url,
        formats=['markdown', 'html'],
        only_main_content=True
    )

    if result['success']:
        logger.info(f"크롤링 성공: {url}")
        # 결과 저장
        saved_file = file_handler.save_json(result, 'single_page_scrape')
        logger.info(f"결과 저장됨: {saved_file}")
    else:
        logger.error(f"크롤링 실패: {result.get('error')}")

    # 예제 2: 웹사이트 전체 크롤링
    logger.info("\n=== 예제 2: 웹사이트 전체 크롤링 ===")
    base_url = "https://example.com"
    crawl_result = service.crawl_website(
        url=base_url,
        max_pages=5,
        max_depth=2,
        exclude_paths=['/admin', '/login']
    )

    if crawl_result['success']:
        logger.info(f"웹사이트 크롤링 성공: {base_url}")
        # 결과 저장
        saved_files = file_handler.save_crawl_results(crawl_result, prefix='website_crawl')
        logger.info(f"결과 저장됨: {len(saved_files)}개 파일")
    else:
        logger.error(f"크롤링 실패: {crawl_result.get('error')}")

    # 예제 3: 웹사이트 URL 매핑
    logger.info("\n=== 예제 3: 웹사이트 URL 매핑 ===")
    map_result = service.map_website(
        url="https://example.com",
        limit=100,
        include_subdomains=False
    )

    if map_result['success']:
        logger.info(f"URL 매핑 성공")
        urls = map_result.get('urls', [])
        logger.info(f"발견된 URL 개수: {len(urls)}")
        # 결과 저장
        saved_file = file_handler.save_json(map_result, 'url_map')
        logger.info(f"결과 저장됨: {saved_file}")
    else:
        logger.error(f"매핑 실패: {map_result.get('error')}")

    # 예제 4: 구조화된 데이터 추출
    logger.info("\n=== 예제 4: 구조화된 데이터 추출 ===")
    schema = {
        "type": "object",
        "properties": {
            "title": {"type": "string"},
            "description": {"type": "string"},
            "author": {"type": "string"},
            "published_date": {"type": "string"}
        },
        "required": ["title", "description"]
    }

    extract_result = service.extract_structured_data(
        urls=["https://example.com/article1", "https://example.com/article2"],
        schema=schema,
        prompt="Extract article metadata from these pages"
    )

    if extract_result['success']:
        logger.info("구조화된 데이터 추출 성공")
        # 결과 저장
        saved_file = file_handler.save_json(extract_result, 'extracted_data')
        logger.info(f"결과 저장됨: {saved_file}")
    else:
        logger.error(f"추출 실패: {extract_result.get('error')}")


if __name__ == '__main__':
    main()
