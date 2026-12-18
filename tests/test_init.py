import logging
import time

import pytest

from stopky import Stopky


class TestStopky:

    class Test_init:

        def test_default(self):
            timer = Stopky()
            assert isinstance(timer, Stopky)

        class Test_name:

            def test_default(self):
                Stopky._COUNTER = 5
                timer = Stopky()
                assert timer.get_name() == "6"

            def test_custom(self):
                timer = Stopky(name="custom")
                assert timer.get_name() == "custom"

            def test_none_name(self):
                Stopky._COUNTER = 5
                timer = Stopky(name=None)
                assert timer.get_name() == "6"

        class Test_autostart:

            def test_default(self):
                timer = Stopky()
                assert timer.get_status_running()

            def test_autostart_false(self):
                timer = Stopky(autostart=False)
                assert not timer.get_status_running()
                assert timer.total_seconds() == 0

            def test_autostart_true(self):
                timer = Stopky(autostart=True)
                assert timer.get_status_running()
                assert timer.total_seconds() >= 0

        class Test_logger:

            def test_default(self):

                timer = Stopky()
                assert isinstance(timer._logger, logging.Logger)
                assert timer._logger.name == "stopky.stopky"

            def test_custom_logger_child(self):

                custom_logger = logging.getLogger("custom.logger")
                timer = Stopky(logger=custom_logger, logger_child=False)
                assert timer._logger.name == "custom.logger"

            def test_logger_none(self):
                timer = Stopky(logger=None)

                assert isinstance(timer._logger, logging.Logger)
                assert timer._logger.name == "stopky.stopky"

        class Test_logger_child:

            def test_default(self):

                custom_logger = logging.getLogger("custom.logger")
                timer = Stopky(logger=custom_logger)
                assert isinstance(timer._logger, logging.Logger)
                assert timer._logger.name == "custom.logger.Stopky"
                assert timer._logger.parent == custom_logger

            def test_logger_child_false(self):

                with pytest.raises(ValueError):
                    Stopky(logger="wrong", logger_child=False)

        class Test_start_value:

            def test_default(self):
                timer = Stopky(autostart=False)
                assert timer.total_seconds() == 0

            def test_with_value(self):
                timer = Stopky(start_value=5.0)
                assert timer.total_seconds() >= 5.0

    class Test_get_name:

        def test_basic(self):
            timer = Stopky(name="test_name")
            assert timer.get_name() == "test_name"

    class Test_get_status_running:

        def test_basic(self):
            timer = Stopky(autostart=False)
            assert not timer.get_status_running()
            timer.start()
            assert timer.get_status_running()

    class Test_start:

        def test_basic(self):
            timer = Stopky(autostart=False)
            assert not timer.get_status_running()
            FLAG = timer.start()
            assert isinstance(FLAG, bool)
            assert FLAG is True
            assert timer.get_status_running()

        def test_with_value(self):
            timer = Stopky(autostart=False)
            assert not timer.get_status_running()
            assert timer.start(start_value=5.0)
            assert timer.get_status_running()
            assert timer.total_seconds() >= 5.0

        def test_when_running(self):
            timer = Stopky(autostart=True)
            assert timer.get_status_running()
            FLAG = timer.start()
            assert isinstance(FLAG, bool)
            assert FLAG is False
            assert timer.get_status_running()

    class Test_stop:

        def test_basic(self):
            timer = Stopky(autostart=True)
            FLAG = timer.stop()
            assert isinstance(FLAG, bool)
            assert FLAG is True
            assert not timer.get_status_running()

        def test_when_not_running(self):
            timer = Stopky(autostart=False)
            FLAG = timer.stop()
            assert isinstance(FLAG, bool)
            assert FLAG is False
            assert not timer.get_status_running()

    class Test_reset:

        def test_basic(self):
            timer = Stopky(autostart=True)
            assert timer.get_status_running()
            time.sleep(0.5)
            VALUE = timer.total_seconds()
            FLAG = timer.reset()
            assert isinstance(FLAG, bool)
            assert FLAG is True
            assert timer.total_seconds() < VALUE
            assert timer.get_status_running()

        def test_when_not_running(self):
            timer = Stopky(autostart=False)
            FLAG = timer.reset()
            assert isinstance(FLAG, bool)
            assert FLAG is False
            assert not timer.get_status_running()

    class Test_total_seconds:

        def test_basic(self):
            timer = Stopky()
            assert isinstance(timer.total_seconds(), (int, float))

        def test_after_stop(self):
            timer = Stopky(autostart=True)
            time.sleep(0.1)
            timer.stop()
            VALUE = timer.total_seconds()
            time.sleep(0.1)
            assert timer.total_seconds() == VALUE
