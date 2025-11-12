"""
파일 처리 유틸리티
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, List
from datetime import datetime


class FileHandler:
    """크롤링 결과를 파일로 저장하는 핸들러"""

    def __init__(self, output_dir: str = 'output'):
        """
        FileHandler 초기화

        Args:
            output_dir: 출력 디렉토리 경로
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def save_json(self, data: Dict[str, Any], filename: str) -> str:
        """
        JSON 파일로 저장

        Args:
            data: 저장할 데이터
            filename: 파일명

        Returns:
            저장된 파일 경로
        """
        filepath = self.output_dir / f"{filename}.json"
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return str(filepath)

    def save_markdown(self, content: str, filename: str) -> str:
        """
        마크다운 파일로 저장

        Args:
            content: 마크다운 컨텐츠
            filename: 파일명

        Returns:
            저장된 파일 경로
        """
        filepath = self.output_dir / f"{filename}.md"
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return str(filepath)

    def save_html(self, content: str, filename: str) -> str:
        """
        HTML 파일로 저장

        Args:
            content: HTML 컨텐츠
            filename: 파일명

        Returns:
            저장된 파일 경로
        """
        filepath = self.output_dir / f"{filename}.html"
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return str(filepath)

    def save_crawl_results(
        self,
        results: Dict[str, Any],
        prefix: str = 'crawl'
    ) -> Dict[str, str]:
        """
        크롤링 결과를 여러 형식으로 저장

        Args:
            results: 크롤링 결과 데이터
            prefix: 파일명 접두사

        Returns:
            저장된 파일 경로들의 딕셔너리
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        base_filename = f"{prefix}_{timestamp}"

        saved_files = {}

        # JSON 전체 결과 저장
        saved_files['json'] = self.save_json(results, base_filename)

        # 개별 페이지별로 마크다운 저장 (crawl 결과인 경우)
        if 'data' in results and isinstance(results['data'], dict):
            data = results['data']
            if 'data' in data and isinstance(data['data'], list):
                for idx, page in enumerate(data['data']):
                    if 'markdown' in page:
                        page_filename = f"{base_filename}_page_{idx}"
                        saved_files[f'markdown_{idx}'] = self.save_markdown(
                            page['markdown'],
                            page_filename
                        )

        return saved_files

    def load_json(self, filename: str) -> Dict[str, Any]:
        """
        JSON 파일 로드

        Args:
            filename: 파일명

        Returns:
            로드된 데이터
        """
        filepath = self.output_dir / f"{filename}.json"
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    def list_files(self, extension: str = None) -> List[str]:
        """
        출력 디렉토리의 파일 목록

        Args:
            extension: 필터링할 확장자 (예: 'json', 'md')

        Returns:
            파일 경로 리스트
        """
        if extension:
            pattern = f"*.{extension}"
            return [str(f) for f in self.output_dir.glob(pattern)]
        return [str(f) for f in self.output_dir.iterdir() if f.is_file()]
