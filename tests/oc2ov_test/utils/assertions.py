"""


"""

import difflib
import logging
from typing import List, Union

logger = logging.getLogger(__name__)


class AssertionHelper:
    """
    
    """

    @staticmethod
    def _strip_tool_result_prefix(text: str) -> str:
        """
         LLM 
        : '[{"name":"none"}] ...' -> '...'
        """
        import re

        stripped = text.strip()
        tool_prefix_pattern = r"^\s*\[?\{[^}]*\}\]?\s*"
        while re.match(tool_prefix_pattern, stripped):
            remaining = re.sub(tool_prefix_pattern, "", stripped, count=1)
            if remaining == stripped:
                break
            stripped = remaining.strip()
        return stripped if stripped else text

    @staticmethod
    def extract_response_text(response: dict) -> str:
        """
        
        
        """
        if isinstance(response, str):
            return AssertionHelper._strip_tool_result_prefix(response)

        if isinstance(response, dict):
            if "output" in response:
                return AssertionHelper._strip_tool_result_prefix(str(response["output"]))
            if "message" in response:
                return AssertionHelper._strip_tool_result_prefix(str(response["message"]))
            if "content" in response:
                return AssertionHelper._strip_tool_result_prefix(str(response["content"]))
            if "text" in response:
                return AssertionHelper._strip_tool_result_prefix(str(response["text"]))
            if "result" in response and isinstance(response["result"], dict):
                result = response["result"]
                payloads = result.get("payloads")
                if isinstance(payloads, list) and len(payloads) > 0:
                    texts = []
                    for p in payloads:
                        if isinstance(p, dict) and "text" in p:
                            texts.append(str(p["text"]))
                    if texts:
                        return AssertionHelper._strip_tool_result_prefix("\n".join(texts))
                for key in ("output", "text", "content", "message", "response"):
                    if key in result and result[key]:
                        return AssertionHelper._strip_tool_result_prefix(str(result[key]))
                messages = result.get("messages")
                if isinstance(messages, list) and len(messages) > 0:
                    for msg in reversed(messages):
                        if isinstance(msg, dict):
                            role = msg.get("role", "")
                            if role == "assistant":
                                c = msg.get("content", "")
                                if c:
                                    return AssertionHelper._strip_tool_result_prefix(str(c))
            if "choices" in response and len(response["choices"]) > 0:
                choice = response["choices"][0]
                if isinstance(choice, dict):
                    if "message" in choice:
                        msg = choice["message"]
                        if isinstance(msg, dict) and "content" in msg:
                            return str(msg["content"])
                        return str(msg)
                    elif "text" in choice:
                        return str(choice["text"])
                return str(choice)
            if "error" in response:
                return str(response["error"])

        logger.warning("extract_response_text: no text found in response, returning empty string")
        return ""

    @staticmethod
    def assert_keywords_in_response(
        response: Union[dict, str],
        keywords: List[str],
        require_all: bool = True,
        case_sensitive: bool = False,
    ) -> bool:
        """
        

        Args:
            response: 
            keywords: 
            require_all:  True
            case_sensitive:  False

        Returns:
            bool: 
        """
        text = AssertionHelper.extract_response_text(response)

        if not case_sensitive:
            text = text.lower()
            keywords = [kw.lower() for kw in keywords]

        found_keywords = []
        missing_keywords = []

        for keyword in keywords:
            if keyword in text:
                found_keywords.append(keyword)
            else:
                missing_keywords.append(keyword)

        logger.info(f": {found_keywords}")
        if missing_keywords:
            logger.warning(f": {missing_keywords}")

        if require_all:
            success = len(missing_keywords) == 0
        else:
            success = len(found_keywords) > 0

        if success:
            logger.info(" ")
        else:
            logger.error(" ")

        return success

    @staticmethod
    def calculate_similarity(text1: str, text2: str) -> float:
        """
        

        Args:
            text1: 1
            text2: 2

        Returns:
            float:  0.0 - 1.0
        """
        return difflib.SequenceMatcher(None, text1, text2).ratio()

    @staticmethod
    def assert_similarity(
        response: Union[dict, str], expected_text: str, min_similarity: float = 0.6
    ) -> bool:
        """
        

        Args:
            response: 
            expected_text: 
            min_similarity:  0.6

        Returns:
            bool: 
        """
        actual_text = AssertionHelper.extract_response_text(response)
        similarity = AssertionHelper.calculate_similarity(actual_text, expected_text)

        logger.info(f": {expected_text[:100]}...")
        logger.info(f": {actual_text[:100]}...")
        logger.info(f": {similarity:.2%}")

        success = similarity >= min_similarity

        if success:
            logger.info(f"  (>= {min_similarity:.0%})")
        else:
            logger.error(f"  ( >= {min_similarity:.0%},  {similarity:.0%})")

        return success

    @staticmethod
    def assert_any_keyword_in_response(
        response: Union[dict, str], keyword_groups: List[List[str]], case_sensitive: bool = False
    ) -> bool:
        """
        

        Args:
            response: 
            keyword_groups: 
            case_sensitive: 

        Returns:
            bool: 
        """
        text = AssertionHelper.extract_response_text(response)

        if not case_sensitive:
            text = text.lower()

        for i, group in enumerate(keyword_groups):
            for keyword in group:
                kw = keyword if case_sensitive else keyword.lower()
                if kw in text:
                    logger.info(f"  {i + 1} : {keyword}")
                    return True

        logger.error(" ")
        return False
