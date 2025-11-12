"""
데이터 검증 유틸리티
"""

import re
from typing import List
from urllib.parse import urlparse


def is_valid_url(url: str) -> bool:
    """
    URL 유효성 검사

    Args:
        url: 검증할 URL

    Returns:
        유효한 URL이면 True, 아니면 False
    """
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False


def validate_urls(urls: List[str]) -> List[str]:
    """
    URL 리스트 검증

    Args:
        urls: 검증할 URL 리스트

    Returns:
        유효한 URL 리스트

    Raises:
        ValueError: 유효하지 않은 URL이 있을 경우
    """
    invalid_urls = [url for url in urls if not is_valid_url(url)]

    if invalid_urls:
        raise ValueError(f"Invalid URLs found: {', '.join(invalid_urls)}")

    return urls


def is_valid_email(email: str) -> bool:
    """
    이메일 주소 유효성 검사

    Args:
        email: 검증할 이메일 주소

    Returns:
        유효한 이메일이면 True, 아니면 False
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def sanitize_filename(filename: str) -> str:
    """
    파일명에서 특수문자 제거

    Args:
        filename: 원본 파일명

    Returns:
        정제된 파일명
    """
    # 허용되지 않는 문자 제거
    return re.sub(r'[<>:"/\\|?*]', '_', filename)
