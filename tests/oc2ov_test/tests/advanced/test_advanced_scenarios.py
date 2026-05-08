"""


"""

from tests.base_cli_test import BaseOpenClawCLITest
from utils.test_utils import TestData


class TestComplexScenarioMultiUsers(BaseOpenClawCLITest):
    """
    1
    
    """

    def test_multi_users_switch(self):
        """"""
        users = [
            {"name": "A", "age": 22, "region": "", "job": ""},
            {"name": "B", "age": 35, "region": "", "job": ""},
            {"name": "C", "age": 45, "region": "", "job": ""},
        ]

        for user in users:
            session_id = self.generate_unique_session_id(prefix=f"user_{user['name']}")
            self.logger.info(f": {user} (session: {session_id})")
            msg = f"{user['name']}{user['age']}{user['region']}{user['job']}"
            self.send_and_log(msg, session_id=session_id)

            self.smart_wait_for_sync(
                check_message="",
                keywords=[user["name"], str(user["age"]), user["region"], user["job"]],
                timeout=30.0,
            )


class TestComplexScenarioIncrementalInfo(BaseOpenClawCLITest):
    """
    2
    
    """

    def test_incremental_info(self):
        """"""
        steps = [
            "",
            "33",
            "",
            "",
            "",
            "PythonGo",
            "10",
        ]

        self.logger.info("...")
        for i, step in enumerate(steps, 1):
            self.logger.info(f"[{i}/{len(steps)}] : {step}")
            self.send_and_log(step)
            self.wait_for_sync(3)

        self.logger.info("\n[] ")
        resp = self.send_and_log(
            ""
        )

        self.assertAnyKeywordInResponse(
            resp,
            [
                [""],
                ["33", ""],
                [""],
                [""],
                ["", ""],
                ["Python", "Go"],
                ["10", ""],
            ],
            case_sensitive=False,
        )


class TestComplexScenarioSpecialCharacters(BaseOpenClawCLITest):
    """
    3
    
    """

    def test_special_characters(self):
        """"""
        special_messages = [
            "-@#$%^&*()",
            "'\"\\",
            "emoji",
            "\n\n",
        ]

        for msg in special_messages:
            self.logger.info(f": {repr(msg)}")
            self.send_and_log(msg)
            self.wait_for_sync()

        self.logger.info("\n[]")
        resp = self.send_and_log("")

        self.assertAnyKeywordInResponse(
            resp, [["-"], ["", "", ""], [""]], case_sensitive=False
        )


class TestComplexScenarioDataDriven(BaseOpenClawCLITest):
    """
    4
    
    """

    def test_data_driven_users(self):
        """"""
        test_data_names = ["user_xiaoming", "user_xiaohong"]

        for data_name in test_data_names:
            self.logger.info(f": {data_name}")
            session_id = self.generate_unique_session_id(prefix=data_name)
            data = self.get_test_data(data_name)

            if data:
                message = data.input_data.get("message", "")
                self.send_and_log(message, session_id=session_id)

                self.smart_wait_for_sync(
                    check_message="",
                    keywords=data.expected_keywords[0] if data.expected_keywords else [],
                    timeout=30.0,
                )
