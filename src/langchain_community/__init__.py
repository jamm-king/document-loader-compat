"""Compatibility fork of the LangChain Community import package."""

from importlib import metadata

try:
    __version__ = metadata.version("document-loader-compat")
except metadata.PackageNotFoundError:
    __version__ = ""
