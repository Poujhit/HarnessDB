"""
Session 

 session-id 
"""

from tests.base_cli_test import BaseOpenClawCLITest


class TestMemoryPersistence(BaseOpenClawCLITest):
    """
    
    OpenClawOpenViking
    session-id
    """

    def test_memory_persistence_group_a(self):
        """A"""
        self.logger.info("[1/5] A - ")

        self.run_with_test_data(
            data_name="fruit_cherry",
            query_message="",
        )

        self.logger.info("[3/5]  session-id ")
        new_session = self.generate_unique_session_id(prefix="persistence_new_a")

        self.wait_for_sync()

        self.logger.info("[4/5] ")
        response3 = self.send_and_log("", session_id=new_session)

        self.logger.info("[5/5] ")
        self.assertAnyKeywordInResponse(
            response3, [[""], ["", ""]], case_sensitive=False
        )

        self.logger.info("A")

    def test_memory_persistence_group_b(self):
        """B"""
        self.logger.info("[1/5] B - ")

        self.run_with_test_data(
            data_name="fruit_mango",
            query_message="",
        )

        self.logger.info("[3/5]  session-id ")
        new_session = self.generate_unique_session_id(prefix="persistence_new_b")

        self.wait_for_sync()

        self.logger.info("[4/5] ")
        response3 = self.send_and_log("", session_id=new_session)

        self.logger.info("[5/5] ")
        self.assertAnyKeywordInResponse(
            response3, [[""], ["", ""]], case_sensitive=False
        )

        self.logger.info("B")

    def test_memory_persistence_group_c(self):
        """C"""
        self.logger.info("[1/5] C - ")

        self.run_with_test_data(
            data_name="fruit_strawberry",
            query_message="",
        )

        self.logger.info("[3/5]  session-id ")
        new_session = self.generate_unique_session_id(prefix="persistence_new_c")

        self.wait_for_sync()

        self.logger.info("[4/5] ")
        response3 = self.send_and_log("", session_id=new_session)

        self.logger.info("[5/5] ")
        self.assertAnyKeywordInResponse(
            response3, [[""], ["", ""]], case_sensitive=False
        )

        self.logger.info("C")


class TestMemoryPersistenceWithRetry(BaseOpenClawCLITest):
    """
    
    """

    def test_persistence_with_retry(self):
        """"""
        self.logger.info("[1/3] ")
        message = ""

        self.send_with_retry(message, max_retries=3)

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )

        self.logger.info("[2/3] ")
        new_session = self.generate_unique_session_id(prefix="retry_persistence")

        response = self.send_with_retry(
            "",
            session_id=new_session,
            max_retries=3,
        )

        self.logger.info("[3/3] ")
        self.assertAnyKeywordInResponse(response, [[""]], case_sensitive=False)
