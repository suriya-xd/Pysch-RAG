"""Thin client for a running GROBID service (see docker-compose.yml)."""

from pathlib import Path

import httpx

GROBID_URL = "http://localhost:8070"


def pdf_to_tei(pdf_path: Path, base_url: str = GROBID_URL, timeout: float = 180.0) -> str:
    """Send a PDF to GROBID's full-text endpoint and return the TEI XML."""
    with pdf_path.open("rb") as f:
        response = httpx.post(
            f"{base_url}/api/processFulltextDocument",
            files={"input": (pdf_path.name, f, "application/pdf")},
            timeout=timeout,
        )
    response.raise_for_status()
    return response.text
