"""
크롤링 설정 모델
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class ScrapeConfig:
    """단일 URL 크롤링 설정"""
    url: str
    formats: List[str] = field(default_factory=lambda: ['markdown', 'html'])
    only_main_content: bool = True
    include_tags: Optional[List[str]] = None
    exclude_tags: Optional[List[str]] = None


@dataclass
class CrawlConfig:
    """웹사이트 전체 크롤링 설정"""
    url: str
    max_pages: int = 10
    max_depth: int = 2
    exclude_paths: Optional[List[str]] = None
    include_paths: Optional[List[str]] = None
    formats: List[str] = field(default_factory=lambda: ['markdown', 'html'])


@dataclass
class MapConfig:
    """웹사이트 URL 매핑 설정"""
    url: str
    search: Optional[str] = None
    ignore_sitemap: bool = False
    include_subdomains: bool = False
    limit: int = 5000


@dataclass
class ExtractConfig:
    """구조화된 데이터 추출 설정"""
    urls: List[str]
    schema: Dict[str, Any]
    prompt: Optional[str] = None


@dataclass
class FirecrawlConfig:
    """Firecrawl 전역 설정"""
    api_key: Optional[str] = None
    timeout: int = 30
    max_retries: int = 3
    log_level: str = 'INFO'
