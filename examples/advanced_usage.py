"""
Firecrawl 서비스 고급 사용 예제
"""

import os
import sys
from typing import List, Dict, Any

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.services.firecrawl_service import FirecrawlService
from src.models.scrape_config import CrawlConfig, ExtractConfig
from src.utils.logger import setup_logger
from src.utils.file_handler import FileHandler
from src.utils.validators import validate_urls


class AdvancedCrawler:
    """고급 크롤링 기능을 제공하는 래퍼 클래스"""

    def __init__(self, api_key: str):
        self.service = FirecrawlService(api_key=api_key)
        self.file_handler = FileHandler(output_dir='output/advanced')
        self.logger = setup_logger('advanced_crawler')

    def crawl_multiple_websites(
        self,
        configs: List[CrawlConfig]
    ) -> List[Dict[str, Any]]:
        """
        여러 웹사이트를 동시에 크롤링

        Args:
            configs: 크롤링 설정 리스트

        Returns:
            크롤링 결과 리스트
        """
        results = []

        for idx, config in enumerate(configs):
            self.logger.info(f"크롤링 진행 중 ({idx + 1}/{len(configs)}): {config.url}")

            result = self.service.crawl_website(
                url=config.url,
                max_pages=config.max_pages,
                max_depth=config.max_depth,
                exclude_paths=config.exclude_paths,
                include_paths=config.include_paths
            )

            results.append(result)

            # 각 결과 저장
            if result['success']:
                self.file_handler.save_crawl_results(
                    result,
                    prefix=f'multi_crawl_{idx}'
                )

        return results

    def extract_and_aggregate(
        self,
        urls: List[str],
        schema: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        여러 URL에서 데이터를 추출하고 집계

        Args:
            urls: URL 리스트
            schema: 추출 스키마

        Returns:
            집계된 결과
        """
        # URL 검증
        try:
            validate_urls(urls)
        except ValueError as e:
            self.logger.error(f"URL 검증 실패: {e}")
            return {'success': False, 'error': str(e)}

        # 데이터 추출
        result = self.service.extract_structured_data(
            urls=urls,
            schema=schema
        )

        if result['success']:
            # 결과 저장
            self.file_handler.save_json(
                result,
                'aggregated_extraction'
            )

        return result

    def incremental_crawl(
        self,
        base_url: str,
        max_pages: int = 10,
        batch_size: int = 5
    ) -> Dict[str, Any]:
        """
        점진적 크롤링 (배치 단위로 나누어 크롤링)

        Args:
            base_url: 기본 URL
            max_pages: 최대 페이지 수
            batch_size: 배치 크기

        Returns:
            전체 크롤링 결과
        """
        all_results = []
        pages_crawled = 0

        while pages_crawled < max_pages:
            current_batch_size = min(batch_size, max_pages - pages_crawled)

            self.logger.info(
                f"배치 크롤링: {pages_crawled + 1} ~ {pages_crawled + current_batch_size}"
            )

            result = self.service.crawl_website(
                url=base_url,
                max_pages=current_batch_size,
                max_depth=1
            )

            if result['success']:
                all_results.append(result)
                pages_crawled += current_batch_size
            else:
                self.logger.error(f"배치 크롤링 실패: {result.get('error')}")
                break

        # 통합 결과 저장
        combined_result = {
            'success': len(all_results) > 0,
            'base_url': base_url,
            'total_batches': len(all_results),
            'total_pages': pages_crawled,
            'results': all_results
        }

        self.file_handler.save_json(combined_result, 'incremental_crawl')

        return combined_result


def main():
    logger = setup_logger('advanced_example', level='INFO')

    api_key = os.getenv('FIRECRAWL_API_KEY')
    if not api_key:
        logger.error("FIRECRAWL_API_KEY 환경변수를 설정해주세요.")
        return

    crawler = AdvancedCrawler(api_key=api_key)

    # 예제 1: 여러 웹사이트 동시 크롤링
    logger.info("=== 예제 1: 여러 웹사이트 크롤링 ===")
    configs = [
        CrawlConfig(
            url="https://example.com",
            max_pages=5,
            max_depth=2
        ),
        CrawlConfig(
            url="https://example.org",
            max_pages=3,
            max_depth=1,
            exclude_paths=['/admin']
        )
    ]

    results = crawler.crawl_multiple_websites(configs)
    logger.info(f"크롤링 완료: {len(results)}개 사이트")

    # 예제 2: 데이터 추출 및 집계
    logger.info("\n=== 예제 2: 데이터 추출 및 집계 ===")
    schema = {
        "type": "object",
        "properties": {
            "title": {"type": "string"},
            "price": {"type": "number"},
            "category": {"type": "string"}
        }
    }

    urls = [
        "https://example.com/product1",
        "https://example.com/product2"
    ]

    aggregate_result = crawler.extract_and_aggregate(urls, schema)
    if aggregate_result['success']:
        logger.info("데이터 추출 및 집계 완료")

    # 예제 3: 점진적 크롤링
    logger.info("\n=== 예제 3: 점진적 크롤링 ===")
    incremental_result = crawler.incremental_crawl(
        base_url="https://example.com",
        max_pages=20,
        batch_size=5
    )

    if incremental_result['success']:
        logger.info(f"점진적 크롤링 완료: {incremental_result['total_pages']}페이지")


if __name__ == '__main__':
    main()
