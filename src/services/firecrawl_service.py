"""
Firecrawl Web Scraping Service

이 서비스는 Firecrawl API를 사용하여 웹사이트를 크롤링하고
구조화된 데이터로 변환합니다.
"""

import os
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
from firecrawl import FirecrawlApp


class FirecrawlService:
    """Firecrawl을 사용한 웹 크롤링 서비스"""

    def __init__(self, api_key: Optional[str] = None):
        """
        FirecrawlService 초기화

        Args:
            api_key: Firecrawl API 키 (환경변수 FIRECRAWL_API_KEY에서 가져올 수 있음)
        """
        self.api_key = api_key or os.getenv('FIRECRAWL_API_KEY')
        if not self.api_key:
            raise ValueError("Firecrawl API key is required. Set FIRECRAWL_API_KEY environment variable.")

        self.app = FirecrawlApp(api_key=self.api_key)
        self.logger = logging.getLogger(__name__)

    def scrape_url(
        self,
        url: str,
        formats: List[str] = None,
        only_main_content: bool = True,
        include_tags: List[str] = None,
        exclude_tags: List[str] = None
    ) -> Dict[str, Any]:
        """
        단일 URL을 크롤링합니다.

        Args:
            url: 크롤링할 URL
            formats: 반환 형식 리스트 (예: ['markdown', 'html', 'links'])
            only_main_content: 메인 컨텐츠만 추출할지 여부
            include_tags: 포함할 HTML 태그 리스트
            exclude_tags: 제외할 HTML 태그 리스트

        Returns:
            크롤링된 데이터를 포함한 딕셔너리
        """
        try:
            self.logger.info(f"Scraping URL: {url}")

            params = {
                'formats': formats or ['markdown', 'html'],
                'onlyMainContent': only_main_content
            }

            if include_tags:
                params['includeTags'] = include_tags
            if exclude_tags:
                params['excludeTags'] = exclude_tags

            result = self.app.scrape_url(url, params=params)

            self.logger.info(f"Successfully scraped: {url}")
            return {
                'success': True,
                'url': url,
                'data': result,
                'scraped_at': datetime.utcnow().isoformat()
            }

        except Exception as e:
            self.logger.error(f"Error scraping {url}: {str(e)}")
            return {
                'success': False,
                'url': url,
                'error': str(e),
                'scraped_at': datetime.utcnow().isoformat()
            }

    def crawl_website(
        self,
        url: str,
        max_pages: int = 10,
        exclude_paths: List[str] = None,
        include_paths: List[str] = None,
        max_depth: int = 2
    ) -> Dict[str, Any]:
        """
        웹사이트 전체를 크롤링합니다.

        Args:
            url: 크롤링을 시작할 기본 URL
            max_pages: 크롤링할 최대 페이지 수
            exclude_paths: 제외할 경로 패턴 리스트
            include_paths: 포함할 경로 패턴 리스트
            max_depth: 크롤링 최대 깊이

        Returns:
            크롤링된 모든 페이지의 데이터
        """
        try:
            self.logger.info(f"Crawling website: {url}")

            params = {
                'limit': max_pages,
                'maxDepth': max_depth,
                'scrapeOptions': {
                    'formats': ['markdown', 'html']
                }
            }

            if exclude_paths:
                params['excludePaths'] = exclude_paths
            if include_paths:
                params['includePaths'] = include_paths

            result = self.app.crawl_url(url, params=params)

            self.logger.info(f"Successfully crawled website: {url}")
            return {
                'success': True,
                'base_url': url,
                'data': result,
                'crawled_at': datetime.utcnow().isoformat()
            }

        except Exception as e:
            self.logger.error(f"Error crawling {url}: {str(e)}")
            return {
                'success': False,
                'base_url': url,
                'error': str(e),
                'crawled_at': datetime.utcnow().isoformat()
            }

    def map_website(
        self,
        url: str,
        search: Optional[str] = None,
        ignore_sitemap: bool = False,
        include_subdomains: bool = False,
        limit: int = 5000
    ) -> Dict[str, Any]:
        """
        웹사이트의 모든 URL을 매핑합니다 (실제 크롤링 없이 URL만 수집).

        Args:
            url: 매핑할 웹사이트 URL
            search: 검색할 키워드
            ignore_sitemap: sitemap.xml 무시 여부
            include_subdomains: 서브도메인 포함 여부
            limit: 매핑할 최대 URL 수

        Returns:
            발견된 모든 URL 리스트
        """
        try:
            self.logger.info(f"Mapping website: {url}")

            params = {
                'limit': limit,
                'ignoreSitemap': ignore_sitemap,
                'includeSubdomains': include_subdomains
            }

            if search:
                params['search'] = search

            result = self.app.map_url(url, params=params)

            self.logger.info(f"Successfully mapped website: {url}")
            return {
                'success': True,
                'base_url': url,
                'urls': result,
                'mapped_at': datetime.utcnow().isoformat()
            }

        except Exception as e:
            self.logger.error(f"Error mapping {url}: {str(e)}")
            return {
                'success': False,
                'base_url': url,
                'error': str(e),
                'mapped_at': datetime.utcnow().isoformat()
            }

    def extract_structured_data(
        self,
        urls: List[str],
        schema: Dict[str, Any],
        prompt: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        여러 URL에서 구조화된 데이터를 추출합니다.

        Args:
            urls: 크롤링할 URL 리스트
            schema: 추출할 데이터의 스키마 (JSON Schema 형식)
            prompt: 추출을 위한 추가 프롬프트

        Returns:
            구조화된 데이터
        """
        try:
            self.logger.info(f"Extracting structured data from {len(urls)} URLs")

            params = {
                'urls': urls,
                'schema': schema
            }

            if prompt:
                params['prompt'] = prompt

            result = self.app.extract(params=params)

            self.logger.info("Successfully extracted structured data")
            return {
                'success': True,
                'data': result,
                'extracted_at': datetime.utcnow().isoformat()
            }

        except Exception as e:
            self.logger.error(f"Error extracting structured data: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'extracted_at': datetime.utcnow().isoformat()
            }
