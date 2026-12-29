from collections.abc import Iterator
from typing import TypedDict


class LengthItem(TypedDict):
    length: int


class WidthItem(TypedDict):
    width: int


class Rectangle:
    def __init__(self, length: int, width: int) -> None:
        if type(length) is not int:
            raise TypeError("length must be an integer")
        if type(width) is not int:
            raise TypeError("width must be an integer")
        self.length = length
        self.width = width

    def __iter__(self) -> Iterator[LengthItem | WidthItem]:
        yield {"length": self.length}
        yield {"width": self.width}
