"""
.. codeauthor:: Tsuyoshi Hombashi <tsuyoshi.hombashi@gmail.com>
"""

from typing import TYPE_CHECKING, Final

import dataproperty
from mbstrdecoder import MultiByteStrDecoder

from ._null_logger import NullLogger  # type: ignore


if TYPE_CHECKING:
    from ..writer import AbstractTableWriter

MODULE_NAME: Final = "pytablewriter"

try:
    from loguru import logger

    logger.disable(MODULE_NAME)
except ImportError:
    logger = NullLogger()


def set_logger(is_enable: bool, propagation_depth: int = 1) -> None:
    if is_enable:
        logger.enable(MODULE_NAME)
    else:
        logger.disable(MODULE_NAME)

    if propagation_depth <= 0:
        return

    dataproperty.set_logger(is_enable, propagation_depth - 1)

    try:
        import simplesqlite

        simplesqlite.set_logger(is_enable, propagation_depth - 1)
    except ImportError:
        pass

    try:
        import pytablereader

        pytablereader.set_logger(is_enable, propagation_depth - 1)
    except ImportError:
        pass


class WriterLogger:
    @property
    def logger(self):  # type: ignore
        return self.__logger

    def __init__(self, writer: "AbstractTableWriter") -> None:
        self.__writer = writer
        self.__logger = logger

        self.logger.debug(f"created WriterLogger: format={writer.format_name}")

    def __enter__(self) -> "WriterLogger":
        self.logging_start_write()
        return self

    def __exit__(self, *exc):  # type: ignore
        self.logging_complete_write()
        return False

    def logging_start_write(self) -> None:
        pass

    def logging_complete_write(self) -> None:
        pass

    def __get_format_name_message(self) -> str:
        pass

    def __get_table_name_message(self) -> str:
        pass

    def __get_extra_log_entry_list(self) -> list[str]:
        pass

    def __get_typehint_message(self) -> str:
        pass
