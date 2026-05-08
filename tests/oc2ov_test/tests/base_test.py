"""

"""

import logging
import time
import unittest

from config.settings import TEST_CONFIG
from utils.assertions import AssertionHelper
from utils.openclaw_client import OpenClawClient


class BaseOpenClawTest(unittest.TestCase):
    """
    OpenClaw 
    """

    @classmethod
    def setUpClass(cls):
        """
        
        """
        cls.client = OpenClawClient()
        cls.logger = logging.getLogger(cls.__name__)
        cls.wait_time = TEST_CONFIG["wait_time"]
        cls.assertion = AssertionHelper()
        cls.logger.info("=" * 60)
        cls.logger.info(f" {cls.__name__} ")
        cls.logger.info("=" * 60)

    def setUp(self):
        """
        
        """
        self.logger.info("\n" + "-" * 60)
        self.logger.info(f": {self._testMethodName}")

    def wait_for_sync(self, seconds: int = None):
        """
        
        """
        wait_seconds = seconds or self.wait_time
        self.logger.info(f" {wait_seconds} ...")
        time.sleep(wait_seconds)

    def send_and_log(self, message: str, agent_id: str = None):
        """
        
        """
        self.logger.info("\n" + "" * 40)
        self.logger.info("  - ")
        self.logger.info("" * 40)
        self.logger.info(f": {message}")
        if agent_id:
            self.logger.info(f"Agent ID: {agent_id}")

        response = self.client.send_message(message, agent_id)

        self.logger.info("\n" + "" * 40)
        self.logger.info("  - ")
        self.logger.info("" * 40)

        response_text = self.assertion.extract_response_text(response)
        self.logger.info(f": {response_text}")

        self.logger.info("" * 40 + "\n")
        return response

    def assertKeywordsInResponse(
        self, response, keywords, require_all=True, case_sensitive=False, msg=None
    ):
        """
        
        """
        success = self.assertion.assert_keywords_in_response(
            response, keywords, require_all, case_sensitive
        )
        self.assertTrue(success, msg or f": {keywords}")

    def assertSimilarity(self, response, expected_text, min_similarity=0.6, msg=None):
        """
        
        """
        success = self.assertion.assert_similarity(response, expected_text, min_similarity)
        self.assertTrue(success, msg or f" >= {min_similarity:.0%}")

    def assertAnyKeywordInResponse(self, response, keyword_groups, case_sensitive=False, msg=None):
        """
        
        """
        success = self.assertion.assert_any_keyword_in_response(
            response, keyword_groups, case_sensitive
        )
        self.assertTrue(success, msg or "")

    def tearDown(self):
        """
        
        """
        self.logger.info(f": {self._testMethodName}")

    @classmethod
    def tearDownClass(cls):
        """
        
        """
        cls.logger.info("\n" + "=" * 60)
        cls.logger.info(f" {cls.__name__} ")
        cls.logger.info("=" * 60)
