"""
 CRUD 

"""

import time

from tests.base_cli_test import BaseOpenClawCLITest
from tests.p0.test_context_engine import OVSessionVerifier


class TestMemoryRead(BaseOpenClawCLITest):
    """
    
    
    
    """

    def test_memory_read_verify(self):
        """"""
        session_id = self.generate_unique_session_id(prefix="read_verify")
        verifier = OVSessionVerifier()

        self.logger.info("[1/4]  OV session ")
        before_sessions = verifier.list_session_ids()

        self.logger.info("[2/4] ")
        message = "-40"
        self.send_and_retry_on_timeout(message, session_id=session_id)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["", ""],
            timeout=30.0,
            session_id=session_id,
        )

        self.logger.info("[3/4]  commit ")
        ov_session_id = verifier.find_new_session_id(before_sessions)
        if ov_session_id:
            task_id = verifier.commit_session(ov_session_id)
            if task_id:
                result = verifier.poll_task_until_done(task_id)
                if result:
                    self.logger.info(f"  Commit : {result.get('status')}")
        time.sleep(5)

        self.logger.info("[4/4] ")
        queries = [
            (
                "",
                [["", "", "", ""]],
                "",
            ),
            (
                "",
                [["", "", "", ""]],
                "",
            ),
        ]

        for query, expected_keywords, desc in queries:
            self.logger.info(f"  : {query} (: {desc})")
            resp = self.send_and_retry_on_timeout(query, session_id=session_id)
            self.assertAnyKeywordInResponse(resp, expected_keywords, case_sensitive=False)


class TestMemoryUpdate(BaseOpenClawCLITest):
    """
    
    
    
    """

    def test_memory_update_verify(self):
        """"""
        self.logger.info("[1/4] ")
        self.send_and_log("28")

        self.smart_wait_for_sync(
            check_message="",
            keywords=["28"],
            timeout=30.0,
        )

        self.logger.info("[2/4] 29")
        self.send_and_log("29")

        self.smart_wait_for_sync(
            check_message="",
            keywords=["29"],
            timeout=30.0,
        )

        self.logger.info("[3/4] ")
        resp1 = self.send_and_retry_on_timeout("")
        self.assertAnyKeywordInResponse(
            resp1, [["29", ""], [""]], case_sensitive=False
        )

        self.logger.info("[4/4] ")
        self.send_and_log("")

        self.smart_wait_for_sync(
            check_message="",
            keywords=[""],
            timeout=30.0,
        )


class TestMemoryDelete(BaseOpenClawCLITest):
    """
    
    
    
    """

    def test_memory_delete_verify(self):
        """"""
        session_id = self.generate_unique_session_id(prefix="delete_verify")
        verifier = OVSessionVerifier()
        before_sessions = verifier.list_session_ids()

        self.logger.info("[1/4] ")
        self.send_and_retry_on_timeout("temp12345", session_id=session_id)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["temp12345"],
            timeout=30.0,
            session_id=session_id,
        )

        self.logger.info("[2/4] ")
        resp1 = self.send_and_retry_on_timeout("", session_id=session_id)
        self.assertAnyKeywordInResponse(resp1, [["temp12345"]], case_sensitive=False)

        self.logger.info("[3/4]  commit")
        self.send_and_retry_on_timeout(
            "", session_id=session_id
        )
        ov_session_id = verifier.find_new_session_id(before_sessions)
        if ov_session_id:
            task_id = verifier.commit_session(ov_session_id)
            if task_id:
                verifier.poll_task_until_done(task_id)
        self.wait_for_sync(session_id=session_id)

        self.logger.info("[4/4] ")
        resp2 = self.send_and_retry_on_timeout(
            "",
            session_id=session_id,
            timeout=300,
        )
        self.logger.info("")
        self.assertAnyKeywordInResponse(
            resp2,
            [
                [
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "",
                    "deleted",
                    "expired",
                    "no longer",
                ]
            ],
            case_sensitive=False,
        )


class TestMemoryUpdateOverwrite(BaseOpenClawCLITest):
    """
    
    OpenViking
    
    group_b/group_c  p1 group_a 
    """

    def test_memory_update_overwrite_group_a(self):
        """A30318"""
        self.logger.info("[1/4] A - 30")
        session_a = self.generate_unique_session_id(prefix="update_overwrite_a")

        self.send_and_log("30", session_id=session_a)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["30"],
            timeout=30.0,
            session_id=session_a,
        )

        self.logger.info("[2/4] 318")
        self.send_and_log("318", session_id=session_a)

        self.smart_wait_for_sync(
            check_message="",
            keywords=["31"],
            timeout=30.0,
            session_id=session_a,
        )

        self.logger.info("[3/4] ")
        response = self.send_and_retry_on_timeout(
            "", session_id=session_a
        )

        self.logger.info("[4/4] 31830")
        self.assertAnyKeywordInResponse(
            response, [["31", ""], ["8", ""]], case_sensitive=False
        )

        self.logger.info("A")
