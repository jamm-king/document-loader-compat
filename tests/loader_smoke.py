"""Emit a JSON snapshot that can be compared with the upstream wheel."""

import asyncio
import json
import sys
from importlib import metadata
from pathlib import Path
from tempfile import TemporaryDirectory


def snapshot():
    import requests
    from langchain_community import document_loaders
    from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
    from pypdf import PdfWriter

    class FixtureAdapter(requests.adapters.BaseAdapter):
        def send(self, request, **kwargs):
            response = requests.Response()
            response.url = request.url
            response.status_code = 200
            response.encoding = "utf-8"
            response._content = (
                b'<html lang="ko"><head><title>Fixture</title>'
                b'<meta name="description" content="Fixture description"></head>'
                b'<body><p>Hello</p></body></html>'
            )
            return response

        def close(self):
            pass

    def documents(loader):
        docs = loader.load()
        assert list(loader.lazy_load()) == docs
        return [doc.model_dump() for doc in docs]

    with TemporaryDirectory() as fixture_dir:
        text_path = Path(fixture_dir) / "notes.txt"
        text_path.write_text("안녕하세요\nHello", encoding="utf-8")
        text_loader = TextLoader(str(text_path), encoding="utf-8")
        text_docs = documents(text_loader)
        assert text_docs[0]["page_content"] == "안녕하세요\nHello"
        assert asyncio.run(text_loader.aload()) == text_loader.load()

        pdf_path = Path(fixture_dir) / "report.pdf"
        writer = PdfWriter()
        writer.add_blank_page(width=100, height=100)
        writer.add_blank_page(width=100, height=100)
        writer.write(pdf_path)
        pdf_docs = documents(PyPDFLoader(str(pdf_path)))
        assert [doc["metadata"]["page"] for doc in pdf_docs] == [0, 1]

        for doc in text_docs + pdf_docs:
            for key in ("source", "file_path"):
                if key in doc["metadata"]:
                    doc["metadata"][key] = Path(doc["metadata"][key]).name

        with requests.Session() as session:
            session.mount("https://example.invalid/", FixtureAdapter())
            loader = WebBaseLoader("https://example.invalid/", session=session)
            web_docs = documents(loader)
        assert web_docs[0]["metadata"]["title"] == "Fixture"

    return {
        "exports": sorted(document_loaders.__all__),
        "text": text_docs,
        "pdf": pdf_docs,
        "web": web_docs,
    }


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.path.insert(0, sys.argv[1])
    else:
        assert metadata.version("document-loader-compat")
        for package in ("langchain", "langchain-classic", "langchain-community", "langchain-text-splitters"):
            try:
                metadata.distribution(package)
            except metadata.PackageNotFoundError:
                continue
            raise AssertionError(f"Core-only test environment includes {package}")

        from langchain_community.document_loaders.parsers.documentloader_adapter import (
            DocumentLoaderAsParser,
        )
        from langchain_core.document_loaders import BaseBlobParser

        assert issubclass(DocumentLoaderAsParser, BaseBlobParser)
    print(json.dumps(snapshot(), sort_keys=True))
