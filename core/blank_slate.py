import re
from pathlib import Path
from typing import List, Optional, Tuple


EMBEDDED_YEAR_RE = re.compile(
    r'\((\d{4})(?:\s*[-\u2013\u2014]\s*(\d{4}))?\)'
)
SERIES_ID_RE = re.compile(r'\b(tt\d{7,8}|tvdb\d+)\b', re.IGNORECASE)
SEASON_FOLDER_RE = re.compile(r'(?:season\s*\d+|s\d+)', re.IGNORECASE)


def extract_existing_series_metadata(
    file: Path,
    show_text: str,
) -> Tuple[Optional[str], List[str]]:
    """Return a year and IDs already present in the source series folder/title."""
    series_folder = file.parent
    if SEASON_FOLDER_RE.fullmatch(series_folder.name):
        series_folder = series_folder.parent

    source_folder_text = series_folder.name
    year = None
    for text in (source_folder_text, show_text):
        match = EMBEDDED_YEAR_RE.search(text)
        if match:
            start, end = match.groups()
            year = f"{start}-{end}" if end and end != start else start
            break

    ids = []
    seen_ids = set()
    for text in (source_folder_text, show_text):
        for match in SERIES_ID_RE.finditer(text):
            series_id = match.group(1)
            if series_id.casefold() not in seen_ids:
                ids.append(series_id)
                seen_ids.add(series_id.casefold())

    return year, ids
