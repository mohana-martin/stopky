# Python Standard Library imports
from __future__ import annotations
from typing import Optional
import logging
import time
import threading

_lock = threading.RLock()


class Stopky(object):

    _COUNTER: int = 0

    def __init__(
        self,
        name: Optional[str] = None,
        autostart: bool = True,
        start_value: float = 0.0,
        logger: Optional[logging.Logger] = None,
        logger_child: bool = True,
    ) -> None:
        """Stopky - the simplest timer class.

        This class provides a timer that:
         - does not get affected by system clock updates,
         - does not get affected by daylight saving,
         - and can be started, stopped, and reset like a stopwatch.

        Parameters
        ----------
        name : str, optional
            Name of the timer (used for logging), by default ""
        autostart : bool, optional
            Flag to start the timer at initialization, by default True
        start_value : float, optional
            Initial timer reading in seconds, by default 0
        logger : Optional[logging.Logger], optional
            Logger instance to use for logging, by default None (uses module-level logger). If provided, the logger will be a child of the provided logger with the class name as its name.
        logger_child : bool, optional
            Flag indicating whether a child logger should be generated from the provided logger, by default True
        """

        if logger is None:
            self._logger = logging.getLogger(__name__)
        elif not isinstance(logger, logging.Logger):
            raise TypeError("Invalid logger provided.")
        elif logger_child:
            self._logger = logger.getChild(self.__class__.__name__)
        else:
            self._logger = logger

        if name is None:
            with _lock:
                Stopky._COUNTER += 1
                self.__NAME = str(self._COUNTER)
        else:
            self.__NAME = name
        self.__time_stop: Optional[float] = None
        self.__time_start: Optional[float] = None
        self._logger.info(f"Created {self.__get_log_name()}.")

        if autostart:
            self.start(start_value=start_value)

    def __get_log_name(self) -> str:
        NAME = self.get_name()
        return f"Timer {NAME}"

    def get_name(self) -> str:
        """Returns the name of the timer.

        Returns
        -------
        str
            Name of the timer.
        """
        return self.__NAME

    def get_status_running(self) -> bool:
        """Checks if the timer is currently running.

        Returns
        -------
        bool
            True if the timer is running, False otherwise.
        """
        return self.__time_start is not None and self.__time_stop is None

    def start(self, start_value: float = 0.0) -> bool:
        """Starts the timer.

        Parameters
        ----------
        start_value : float, optional
            Initial timer reading in seconds, by default 0.0

        Returns
        -------
        bool
            True if the timer was successfully started, False if it was already running.
        """
        if self.get_status_running():
            self._logger.warning(f"{self.__get_log_name()} already running.")
            return False
        self.__time_start = time.perf_counter() - start_value
        self.__time_stop = None
        self._logger.info(f"Started {self.__get_log_name()}.")
        return True

    def reset(self) -> bool:
        """Resets the timer.

        Returns
        -------
        bool
            True if the timer was successfully reset, False if it was not running.
        """
        if not self.get_status_running():
            self._logger.warning(f"{self.__get_log_name()} is not running.")
            return False
        self.__time_start = time.perf_counter()
        self.__time_stop = None
        self._logger.info(f"Reset {self.__get_log_name()}.")
        return True

    def stop(self) -> bool:
        """Stops the timer.

        Returns
        -------
        bool
            True if the timer was successfully stopped, False if it was not running.
        """
        if not self.get_status_running():
            self._logger.warning(f"{self.__get_log_name()} is not running.")
            return False
        self.__time_stop = time.perf_counter()
        self._logger.info(f"Stopped {self.__get_log_name()}.")
        return True

    def total_seconds(self) -> float:
        """Returns the total elapsed time in seconds.

        Returns
        -------
        float
            Total elapsed time in seconds.
        """
        if self.get_status_running():
            # NOTE: the assertion is added to force mypy to recognize that __time_start is not None
            assert self.__time_start is not None
            return time.perf_counter() - self.__time_start
        if self.__time_stop is None:
            self._logger.warning(f"{self.__get_log_name()} has never ever run.")
            return 0.0
        # NOTE: the assertion is added to force mypy to recognize that __time_start is not None
        assert self.__time_start is not None
        return self.__time_stop - self.__time_start
