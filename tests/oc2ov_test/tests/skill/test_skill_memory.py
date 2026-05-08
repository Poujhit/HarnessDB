"""



"""

from tests.base_cli_test import BaseOpenClawCLITest


class TestSkillExperiencePrecipitation(BaseOpenClawCLITest):
    """
    P1
    
    
    """

    def test_skill_experience_group_a(self):
        """A-"""
        self.logger.info("[1/2] A - 1")
        session_a = self.generate_unique_session_id(prefix="skill_exp_a")

        self.send_and_log("25", session_id=session_a)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/2] 2")
        response2 = self.send_and_log("", session_id=session_a)

        self.assertAnyKeywordInResponse(response2, [["", "25", ""]], case_sensitive=False)

        self.logger.info("A")

    def test_skill_experience_group_b(self):
        """B"""
        self.logger.info("[1/2] B - 1")
        session_b = self.generate_unique_session_id(prefix="skill_exp_b")

        self.send_and_log("", session_id=session_b)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/2] 2")
        response2 = self.send_and_log("", session_id=session_b)

        self.assertAnyKeywordInResponse(
            response2, [["", "", ""]], case_sensitive=False
        )

        self.logger.info("B")

    def test_skill_experience_group_c(self):
        """C"""
        self.logger.info("[1/3] C - 1")
        session_c = self.generate_unique_session_id(prefix="skill_exp_c")

        self.send_and_log("", session_id=session_c)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/3] 2")
        self.send_and_log("", session_id=session_c)
        self.wait_for_sync()

        self.logger.info("[3/3] 3")
        response3 = self.send_and_log("", session_id=session_c)

        self.assertAnyKeywordInResponse(response3, [["", ""]], case_sensitive=False)

        self.logger.info("C")


class TestSkillMemoryLogVerification(BaseOpenClawCLITest):
    """
    P0
    OpenViking
    
    """

    def test_skill_log_group_a(self):
        """A"""
        self.logger.info("[1/2] A - ")
        session_a = self.generate_unique_session_id(prefix="skill_log_a")

        response = self.send_and_log("A", session_id=session_a)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["A"],
            timeout=30.0,
        )

        self.logger.info("[2/2] ")
        self.logger.info("OpenClaw")
        self.logger.info(" /tmp/openclaw/openclaw-{}.log")
        self.logger.info(" 'memory-openviking'")

        self.assertAnyKeywordInResponse(response, [["A", ""]], case_sensitive=False)

        self.logger.info("A")

    def test_skill_log_group_b(self):
        """B2"""
        self.logger.info("[1/2] B - ")
        session_b = self.generate_unique_session_id(prefix="skill_log_b")

        response = self.send_and_log("B", session_id=session_b)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["B"],
            timeout=30.0,
        )

        self.logger.info("[2/2] ")
        self.assertAnyKeywordInResponse(response, [["B", ""]], case_sensitive=False)

        self.logger.info("B")

    def test_skill_log_group_c(self):
        """C3"""
        self.logger.info("[1/2] C - ")
        session_c = self.generate_unique_session_id(prefix="skill_log_c")

        response = self.send_and_log("C2026-03-24", session_id=session_c)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["C"],
            timeout=30.0,
        )

        self.logger.info("[2/2] ")
        self.assertAnyKeywordInResponse(response, [["C", "2026-03-24"]], case_sensitive=False)

        self.logger.info("C")


class TestSkillMemoryWithRetry(BaseOpenClawCLITest):
    """
    
    """

    def test_skill_with_retry(self):
        """"""
        self.logger.info("[1/2] ")
        session = self.generate_unique_session_id(prefix="skill_retry")

        self.send_with_retry("", session_id=session, max_retries=3)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/2] ")
        response = self.send_with_retry("", session_id=session, max_retries=3)
        self.assertAnyKeywordInResponse(response, [[""]], case_sensitive=False)
