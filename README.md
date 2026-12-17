# Document Loader Compat

Document Loader Compat is an independent fork of `langchain-community==0.4.2` for projects that use `langchain_community.document_loaders`. It preserves the original import path and bundles the upstream implementation, including the modules used by individual loaders. Its runtime requirements do not include the `langchain-community` distribution.

## Install

Use a fresh virtual environment. Install a built release candidate wheel with pip.

```bash
python -m pip install "./document_loader_compat-0.1.0rc3-py3-none-any.whl[basic-loaders]"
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

## Compatibility

The baseline is upstream 0.4.2, including its public exports, loader submodules and aliases. `DocumentLoaderAsParser` uses the base types from `langchain-core`. The package entry point uses the fork's distribution metadata for `langchain_community.__version__`.

The fork and the upstream distribution both install into `langchain_community`. Install only one of them in an environment. If another dependency declares `Requires-Dist: langchain-community`, update that dependency before switching. Python package installers resolve that declaration by distribution name.

This release candidate inherits upstream behavior and limitations. Only integrations exercised by the smoke tests have been run end to end. When exposing a network loader to untrusted input, apply your application's URL restrictions and review the behavior of the chosen loader before deployment.

## Build from source

```bash
python -m pip install build
python -m build
```

Upstream source: [LangChain Community](https://github.com/langchain-ai/langchain-community). The baseline wheel is [available on PyPI](https://pypi.org/project/langchain-community/0.4.2/#files) with SHA-256 `84dd8c5122532394d5b6849a5fc9995ef28e4f77227daeb09f24b3d942e9e466`. Original code is distributed under the included MIT license.
