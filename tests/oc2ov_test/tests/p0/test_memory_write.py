"""
P0 - 
OpenVikingOpenClaw
"""

from tests.base_cli_test import BaseOpenClawCLITest
from utils.test_utils import TestData


class TestMemoryWriteGroupA(BaseOpenClawCLITest):
    """
    A
    OpenVikingOpenClaw
    
    """

    def test_memory_write_basic_info(self):
        """"""
        self.logger.info("[1/4] ")

        self.run_with_test_data("user_xiaoming")

        self.logger.info("A")


class TestMemoryWriteGroupB(BaseOpenClawCLITest):
    """
    B
    
    
    """

    def test_memory_write_rich_info(self):
        """"""
        self.logger.info("[1/3] ")

        self.run_with_test_data("user_xiaohong")

        self.logger.info("B")


class TestMemoryWriteAutoSession(BaseOpenClawCLITest):
    """
     Session ID 
     session_id 
    """

    def test_auto_session_basic(self):
        """ session_id """
        self.logger.info(" Session ID ")

        message = "28"
        self.send_and_log(message)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["", "28"],
            timeout=30.0,
        )

    def test_custom_session_prefix(self):
        """ session_id """
        custom_session = self.generate_unique_session_id(prefix="custom_write")
        self.logger.info(f" session: {custom_session}")

        message = ""
        self.send_and_log(message, session_id=custom_session)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )
