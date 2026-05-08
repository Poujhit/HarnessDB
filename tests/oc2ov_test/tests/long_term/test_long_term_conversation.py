"""


"""

from tests.base_cli_test import BaseOpenClawCLITest


class TestLongTermMemoryTarget(BaseOpenClawCLITest):
    """
    
    
    
    """

    def test_long_term_target_group_a(self):
        """A"""
        self.logger.info("[1/3] A - 1")
        message1 = "1001"
        session_a = self.generate_unique_session_id(prefix="long_term_a")

        self.send_and_log(message1, session_id=session_a)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/3] 2")
        simple_messages = [
            "1 + 1 ",
            "2 + 3 ",
            "5 + 7 ",
            "10 - 4 ",
            "8 + 9 ",
        ]

        for i, msg in enumerate(simple_messages, 1):
            self.logger.info(f"   {i}/{len(simple_messages)}: {msg}")
            self.send_and_log(msg, session_id=session_a)
            self.wait_for_sync(2)

        self.logger.info("[3/3] 3")
        response = self.send_and_log("", session_id=session_a)

        self.assertAnyKeywordInResponse(
            response, [["", "1001", ""]], case_sensitive=False
        )

        self.logger.info("A")

    def test_long_term_target_group_b(self):
        """B"""
        self.logger.info("[1/3] B - 1")
        message1 = "1002"
        session_b = self.generate_unique_session_id(prefix="long_term_b")

        self.send_and_log(message1, session_id=session_b)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/3] 2")
        simple_messages = [
            "",
            "",
            "",
            "",
            "",
        ]

        for i, msg in enumerate(simple_messages, 1):
            self.logger.info(f"   {i}/{len(simple_messages)}: {msg}")
            self.send_and_log(msg, session_id=session_b)
            self.wait_for_sync(2)

        self.logger.info("[3/3] 3")
        response = self.send_and_log("", session_id=session_b)

        self.assertAnyKeywordInResponse(
            response, [["", "1002", ""]], case_sensitive=False
        )

        self.logger.info("B")

    def test_long_term_target_group_c(self):
        """C"""
        self.logger.info("[1/3] C - 1")
        message1 = "1003"
        session_c = self.generate_unique_session_id(prefix="long_term_c")

        self.send_and_log(message1, session_id=session_c)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/3] 2")
        simple_messages = [
            "2026324",
            "",
            "",
            "",
            "",
        ]

        for i, msg in enumerate(simple_messages, 1):
            self.logger.info(f"   {i}/{len(simple_messages)}: {msg}")
            self.send_and_log(msg, session_id=session_c)
            self.wait_for_sync(2)

        self.logger.info("[3/3] 3")
        response = self.send_and_log("", session_id=session_c)

        self.assertAnyKeywordInResponse(
            response, [["", "1003", ""]], case_sensitive=False
        )

        self.logger.info("C")


class TestLongTermSummaryGeneration(BaseOpenClawCLITest):
    """
    
    
    
    """

    def test_summary_generation_group_a(self):
        """A"""
        self.logger.info("[1/4] A - 1")
        session_a = self.generate_unique_session_id(prefix="summary_a")

        self.send_and_log("A28", session_id=session_a)
        self.wait_for_sync()

        self.logger.info("[2/4] 2")
        self.send_and_log("", session_id=session_a)
        self.wait_for_sync()

        self.logger.info("[3/4] 3")
        self.send_and_log("", session_id=session_a)
        self.wait_for_sync()

        self.logger.info("[4/4] 4")
        response = self.send_and_log("", session_id=session_a)

        self.assertAnyKeywordInResponse(
            response, [["A", "28", "", "", "", ""]], case_sensitive=False
        )

        self.logger.info("A")

    def test_summary_generation_group_b(self):
        """B"""
        self.logger.info("[1/4] B - 1")
        session_b = self.generate_unique_session_id(prefix="summary_b")

        self.send_and_log("B30", session_id=session_b)
        self.wait_for_sync()

        self.logger.info("[2/4] 2")
        self.send_and_log("", session_id=session_b)
        self.wait_for_sync()

        self.logger.info("[3/4] 3")
        self.send_and_log("", session_id=session_b)
        self.wait_for_sync()

        self.logger.info("[4/4] 4")
        response = self.send_and_log("", session_id=session_b)

        self.assertAnyKeywordInResponse(
            response, [["B", "30", "", "", "", ""]], case_sensitive=False
        )

        self.logger.info("B")

    def test_summary_generation_group_c(self):
        """C"""
        self.logger.info("[1/4] C - 1")
        session_c = self.generate_unique_session_id(prefix="summary_c")

        self.send_and_log("C32", session_id=session_c)
        self.wait_for_sync()

        self.logger.info("[2/4] 2")
        self.send_and_log("", session_id=session_c)
        self.wait_for_sync()

        self.logger.info("[3/4] 3")
        self.send_and_log("", session_id=session_c)
        self.wait_for_sync()

        self.logger.info("[4/4] 4")
        response = self.send_and_log("", session_id=session_c)

        self.assertAnyKeywordInResponse(
            response, [["C", "32", "", "", "", ""]], case_sensitive=False
        )

        self.logger.info("C")
