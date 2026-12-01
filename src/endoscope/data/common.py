from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import NamedTuple


class Color(ABC):
    @abstractmethod
    def rgba_bytes(self) -> bytes:
        pass


@dataclass
class ColorRGB(Color):
    r: int
    g: int
    b: int

    @staticmethod
    def from_rgba(rgba: ColorRGBA) -> ColorRGB:
        return ColorRGB(rgba.r, rgba.g, rgba.b)

    def rgba_bytes(self) -> bytes:
        return bytes((self.r, self.g, self.b, 255))
    
    def __str__(self) -> str:
        return f"{self.r:02X}{self.g:02X}{self.b:02X}"


@dataclass
class ColorRGBA(Color):
    r: int
    g: int
    b: int
    a: int

    @classmethod
    def from_rgb(cls, rgb: ColorRGB, a: int = 255) -> ColorRGBA:
        return ColorRGBA(rgb.r, rgb.g, rgb.b, a)

    def rgba_bytes(self) -> bytes:
        return bytes((self.r, self.g, self.b, self.a))


class Slot(NamedTuple):
    offset: int
    size: int
