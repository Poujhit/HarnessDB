"""
 - 
Session ID 
"""

from tests.base_cli_test import BaseOpenClawCLITest
from utils.test_utils import TestData


class TestEnhancedFeatures(BaseOpenClawCLITest):
    """
    
     Session ID 
    """

    def test_auto_session_id(self):
        """
         Session ID 
        -  session_id
        -  self.current_session_id 
        """
        self.logger.info(f" Session ID: {self.current_session_id}")

        message = "25"
        response = self.send_and_log(message)

        self.wait_for_sync()

        response2 = self.send_and_log("")
        self.assertAnyKeywordInResponse(response2, [["", "25"]])

    def test_custom_session_id(self):
        """
         Session ID
        -  generate_unique_session_id()  session_id
        - 
        """
        custom_session = self.generate_unique_session_id(prefix="custom_test")
        self.logger.info(f" Session ID: {custom_session}")

        message = ""
        response = self.send_and_log(message, session_id=custom_session)

        self.wait_for_sync()

        response2 = self.send_and_log("", session_id=custom_session)
        self.assertAnyKeywordInResponse(response2, [[""]])

    def test_smart_wait(self):
        """
        
        -  smart_wait_for_sync() 
        - 
        """
        message = ""
        self.send_and_log(message)

        success = self.smart_wait_for_sync(
            check_message="",
            keywords=["", ""],
            timeout=30.0,
            poll_interval=2.0,
        )

        self.assertTrue(success, "")

    def test_retry_on_failure(self):
        """
        
        -  send_with_retry() 
        -  send_and_log(retry_on_failure=True) 
        """
        message = ""

        response = self.send_with_retry(
            message,
            max_retries=3,
        )

        self.wait_for_sync()

        response2 = self.send_and_log("", retry_on_failure=True)
        self.assertAnyKeywordInResponse(response2, [[""]])

    def test_data_driven_with_default_data(self):
        """
        
        -  get_test_data() 
        -  run_with_test_data() 
        """
        _, query_response = self.run_with_test_data(
            data_name="user_xiaoming",
            query_message="",
        )

        self.assertIsNotNone(query_response)

    def test_data_driven_with_custom_data(self):
        """
        
        -  TestData 
        -  data_manager
        """
        custom_data = TestData(
            name="custom_user",
            description="",
            input_data={
                "message": "",
            },
            expected_keywords=[
                [""],
                [""],
            ],
            tags=["custom", "user"],
        )

        self.data_manager.register_data(custom_data)

        _, query_response = self.run_with_test_data(
            data_name="custom_user",
            query_message="",
        )

        self.assertIsNotNone(query_response)

    def test_combined_features(self):
        """
        
        -  Session ID
        - 
        - 
        - 
        """
        data = self.get_test_data("fruit_cherry")
        self.assertIsNotNone(data, "")

        message = data.input_data.get("message")
        self.send_and_log(message, retry_on_failure=True)

        success = self.smart_wait_for_sync(
            check_message="",
            keywords=data.expected_keywords[0],
            timeout=30.0,
        )

        self.assertTrue(success, "")


class TestDataDrivenTests(BaseOpenClawCLITest):
    """
    
    
    """

    def test_fruit_cherry(self):
        """ - """
        _, response = self.run_with_test_data(
            data_name="fruit_cherry",
            query_message="",
        )
        self.assertIsNotNone(response)

    def test_fruit_mango(self):
        """ - """
        _, response = self.run_with_test_data(
            data_name="fruit_mango",
            query_message="",
        )
        self.assertIsNotNone(response)

    def test_fruit_strawberry(self):
        """ - """
        _, response = self.run_with_test_data(
            data_name="fruit_strawberry",
            query_message="",
        )
        self.assertIsNotNone(response)
