"""Resource namespaces for the ApiMask client."""

from apimask.resources.appstore import AppStore
from apimask.resources.content import Content
from apimask.resources.dev import Dev
from apimask.resources.ocr import Ocr
from apimask.resources.pdf import Pdf
from apimask.resources.resume import Resume

__all__ = ["Resume", "AppStore", "Pdf", "Ocr", "Dev", "Content"]
