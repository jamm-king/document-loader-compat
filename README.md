# Document Loader Compat

Document Loader Compat is an independent fork of `langchain-community==0.4.2` for projects that use `langchain_community.document_loaders`. It preserves the original import path and bundles the upstream implementation, including the modules used by individual loaders. Its runtime requirements do not include the `langchain-community` distribution.

## Why use Document Loader Compat?

LangChain ended maintenance of `langchain-community`. This fork lets existing RAG pipelines replace that dependency while keeping their loader imports, calls and `langchain-core` `Document` objects. This is especially useful when downstream code reads fields such as `source` and `page`. The [verified loader coverage](#verified-loader-coverage) describes which behaviors were checked. [LangChain's sunset announcement](https://github.com/langchain-ai/langchain-community/issues/674)

## Migrate an existing project

1. In `requirements.txt` or `pyproject.toml`, replace `langchain-community` with `document-loader-compat[basic-loaders]==0.1.0rc4` if you use `PyPDFLoader` or `WebBaseLoader`. If you only use `TextLoader`, use `document-loader-compat==0.1.0rc4`. Regenerate your lockfile if you use one.
2. Install the updated project in a fresh virtual environment. Both distributions provide the `langchain_community` import namespace, so install one per environment. If another dependency still requires `langchain-community`, resolve that requirement before switching.
3. Keep the existing imports and loader calls in your Python code.

To try the three loaders in a fresh environment, install the release candidate from PyPI.

```bash
python -m pip install "document-loader-compat[basic-loaders]==0.1.0rc4"
```

```python
from langchain_community.document_loaders import TextLoader, PyPDFLoader, WebBaseLoader

docs = TextLoader("notes.txt", encoding="utf-8").load()
```

The base distribution requires `langchain-core`. Choose extras for the features you use:

| Extra | When to use it |
| --- | --- |
| `basic-loaders` | Install `pypdf` for `PyPDFLoader` and `beautifulsoup4` for `WebBaseLoader`. `TextLoader` works with the base installation. |
| `text-splitters` | Use `load_and_split()` with its default splitter or split text with the Telegram and Oracle integrations. The `oracleai` module requires this extra at import time. |
| `classic` | Use bundled integrations that still import `langchain-classic`, such as the legacy agent toolkits and chains. |

Other integrations still require their optional libraries, services and configuration.

## Verified loader coverage

For `0.1.0rc3`, the [smoke tests](https://github.com/jamm-king/document-loader-compat/blob/v0.1.0rc3/tests/loader_smoke.py) ran in a fresh Python 3.13 environment with `[basic-loaders]` and without `langchain-classic`. The tests compared the resulting documents and metadata with `0.1.0rc2`.

| Loader | Verified behavior |
| --- | --- |
| `TextLoader` | UTF-8 text, including Korean characters, through `load()`, `lazy_load()` and `aload()`. |
| `PyPDFLoader` | `load()` and `lazy_load()` on a generated two-page blank PDF, with one document per page and zero-based `page` metadata. |
| `WebBaseLoader` | `load()` and `lazy_load()` on a mocked HTTP response, with extracted HTML text and page metadata. |

The release also preserves all 197 public loader export names. Other loaders and live provider integrations are outside the end-to-end coverage listed above.

## Compatibility

The baseline is upstream 0.4.2, including its public exports, loader submodules and aliases. `DocumentLoaderAsParser` uses the base types from `langchain-core`. The package entry point uses the fork's distribution metadata for `langchain_community.__version__`.

This release candidate inherits upstream behavior and limitations. When exposing a network loader to untrusted input, apply your application's URL restrictions and review the behavior of the chosen loader before deployment.

## Build from source

```bash
python -m pip install build
python -m build
```

Upstream source: [LangChain Community](https://github.com/langchain-ai/langchain-community). The baseline wheel is [available on PyPI](https://pypi.org/project/langchain-community/0.4.2/#files) with SHA-256 `84dd8c5122532394d5b6849a5fc9995ef28e4f77227daeb09f24b3d942e9e466`. Original code is distributed under the included MIT license.
