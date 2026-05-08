"""

 Session ID 
"""

import functools
import logging
import os
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Callable, Dict, List, Optional, TypeVar, Union

logger = logging.getLogger(__name__)

T = TypeVar("T")

FIXED_SESSION_ID = "00000000-0000-0000-0000-000000000001"

_CI_SESSION_NAMESPACE = uuid.UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8")


def _ci_deterministic_uuid(name: str) -> str:
    """ UUIDCI  UUID"""
    return str(uuid.uuid5(_CI_SESSION_NAMESPACE, name))


def _is_ci_environment() -> bool:
    """ CI """
    return bool(
        os.environ.get("CI")
        or os.environ.get("GITHUB_ACTIONS")
        or os.environ.get("GITLAB_CI")
        or os.environ.get("TRAVIS")
        or os.environ.get("CIRCLECI")
        or os.environ.get("JENKINS_URL")
    )


class SessionIdManager:
    """
    Session ID 
     session_id
     CI  session ID session 
    """

    _instance = None
    _session_registry: Dict[str, Dict[str, Any]] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @staticmethod
    def generate_session_id(
        prefix: str = "test",
        include_timestamp: bool = True,
        include_uuid: bool = True,
    ) -> str:
        """
         session_id (UUID )

        OpenClaw  UUID  session ID  SHA256 
         UUID  OpenClaw 

        Args:
            prefix: session_id  ( UUID )
            include_timestamp:  ()
            include_uuid:  UUID ( UUID)

        Returns:
            str: UUID  session_id
        """
        if _is_ci_environment():
            session_id = _ci_deterministic_uuid(f"session:{prefix}")
            logger.info(f"CI  Session ID: {session_id} (prefix: {prefix})")
            return session_id

        session_id = str(uuid.uuid4())
        logger.info(f" Session ID: {session_id} (prefix: {prefix})")
        return session_id

    @staticmethod
    def generate_test_class_session_id(test_class_name: str) -> str:
        """
         session_id

        Args:
            test_class_name: 

        Returns:
            str:  session_id
        """
        if _is_ci_environment():
            session_id = _ci_deterministic_uuid(f"class:{test_class_name}")
            logger.info(
                f"CI  Session ID: {session_id} (class: {test_class_name})"
            )
            return session_id

        return f"test_{test_class_name}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def generate_test_method_session_id(test_class_name: str, test_method_name: str) -> str:
        """
         session_id

        Args:
            test_class_name: 
            test_method_name: 

        Returns:
            str:  session_id
        """
        if _is_ci_environment():
            session_id = _ci_deterministic_uuid(f"method:{test_class_name}:{test_method_name}")
            logger.info(
                f"CI  Session ID: {session_id} "
                f"(class: {test_class_name}, method: {test_method_name})"
            )
            return session_id

        return f"test_{test_class_name}_{test_method_name}_{uuid.uuid4().hex[:8]}"

    def register_session(
        self,
        session_id: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        """
         session

        Args:
            session_id: session ID
            metadata: session 
        """
        self._session_registry[session_id] = {
            "created_at": datetime.now().isoformat(),
            "metadata": metadata or {},
        }
        logger.info(f" session: {session_id}")

    def get_session_info(self, session_id: str) -> Optional[Dict[str, Any]]:
        """
         session 

        Args:
            session_id: session ID

        Returns:
            Optional[Dict[str, Any]]: session 
        """
        return self._session_registry.get(session_id)

    def cleanup_session(self, session_id: str) -> None:
        """
         session

        Args:
            session_id: session ID
        """
        if session_id in self._session_registry:
            del self._session_registry[session_id]
            logger.info(f" session: {session_id}")

    def get_all_sessions(self) -> Dict[str, Dict[str, Any]]:
        """
         session

        Returns:
            Dict[str, Dict[str, Any]]:  session
        """
        return self._session_registry.copy()


class SmartWaiter:
    """
    
    
    """

    def __init__(
        self,
        default_timeout: float = 60.0,
        default_poll_interval: float = 1.0,
        max_poll_interval: float = 10.0,
        exponential_backoff: bool = True,
        backoff_factor: float = 2.0,
    ):
        """
        

        Args:
            default_timeout: 
            default_poll_interval: 
            max_poll_interval: 
            exponential_backoff: 
            backoff_factor: 
        """
        self.default_timeout = default_timeout
        self.default_poll_interval = default_poll_interval
        self.max_poll_interval = max_poll_interval
        self.exponential_backoff = exponential_backoff
        self.backoff_factor = backoff_factor

    def wait_for_condition(
        self,
        condition: Callable[[], bool],
        timeout: Optional[float] = None,
        poll_interval: Optional[float] = None,
        message: str = "",
    ) -> bool:
        """
        

        Args:
            condition:  True 
            timeout: 
            poll_interval: 
            message: 

        Returns:
            bool: 
        """
        timeout = timeout or self.default_timeout
        poll_interval = poll_interval or self.default_poll_interval

        start_time = time.time()
        current_interval = poll_interval
        attempt = 0

        logger.info(f": {message} (: {timeout})")

        while time.time() - start_time < timeout:
            attempt += 1

            try:
                if condition():
                    elapsed = time.time() - start_time
                    logger.info(
                        f" : {message} (: {elapsed:.2f}, : {attempt})"
                    )
                    return True
            except Exception as e:
                logger.warning(f" ( {attempt}): {e}")

            if self.exponential_backoff:
                current_interval = min(
                    current_interval * self.backoff_factor,
                    self.max_poll_interval,
                )

            time.sleep(current_interval)

        elapsed = time.time() - start_time
        logger.warning(f" : {message} (: {elapsed:.2f}, : {attempt})")
        return False

    def wait_for_response_keywords(
        self,
        get_response: Callable[[], Dict[str, Any]],
        keywords: List[str],
        timeout: Optional[float] = None,
        poll_interval: Optional[float] = None,
        require_all: bool = True,
        case_sensitive: bool = False,
    ) -> bool:
        """
        

        Args:
            get_response: 
            keywords: 
            timeout: 
            poll_interval: 
            require_all: 
            case_sensitive: 

        Returns:
            bool: 
        """
        from utils.assertions import AssertionHelper

        def check_keywords() -> bool:
            response = get_response()
            return AssertionHelper.assert_keywords_in_response(
                response, keywords, require_all, case_sensitive
            )

        return self.wait_for_condition(
            check_keywords,
            timeout=timeout,
            poll_interval=poll_interval,
            message=f": {keywords}",
        )

    def smart_wait(
        self,
        base_wait: float = 5.0,
        max_wait: float = 30.0,
        adaptive: bool = True,
    ) -> float:
        """
        

        Args:
            base_wait: 
            max_wait: 
            adaptive: 

        Returns:
            float: 
        """
        wait_time = base_wait

        if adaptive:
            wait_time = min(wait_time * 1.2, max_wait)

        logger.info(f" {wait_time:.1f} ...")
        time.sleep(wait_time)
        return wait_time


class RetryManager:
    """
    
    
    """

    def __init__(
        self,
        max_retries: int = 3,
        base_delay: float = 1.0,
        max_delay: float = 60.0,
        exponential_backoff: bool = True,
        backoff_factor: float = 2.0,
    ):
        """
        

        Args:
            max_retries: 
            base_delay: 
            max_delay: 
            exponential_backoff: 
            backoff_factor: 
        """
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.exponential_backoff = exponential_backoff
        self.backoff_factor = backoff_factor

    def retry_on_exception(
        self,
        exceptions: Union[type, tuple] = Exception,
        on_retry: Optional[Callable[[int, Exception], None]] = None,
    ) -> Callable:
        """
        

        Args:
            exceptions: 
            on_retry: 

        Returns:
            Callable: 
        """

        def decorator(func: Callable[..., T]) -> Callable[..., T]:
            @functools.wraps(func)
            def wrapper(*args, **kwargs) -> T:
                last_exception = None
                delay = self.base_delay

                for attempt in range(self.max_retries + 1):
                    try:
                        return func(*args, **kwargs)
                    except exceptions as e:
                        last_exception = e

                        if attempt < self.max_retries:
                            if on_retry:
                                on_retry(attempt + 1, e)

                            logger.warning(
                                f" {attempt + 1}/{self.max_retries}: {func.__name__} - {e}"
                            )
                            time.sleep(delay)

                            if self.exponential_backoff:
                                delay = min(delay * self.backoff_factor, self.max_delay)
                        else:
                            logger.error(f": {func.__name__} - {e}")
                            raise

                raise last_exception

            return wrapper

        return decorator

    def retry_on_result(
        self,
        condition: Callable[[Any], bool],
        max_retries: Optional[int] = None,
    ) -> Callable:
        """
        

        Args:
            condition:  True 
            max_retries: 

        Returns:
            Callable: 
        """
        retries = max_retries or self.max_retries

        def decorator(func: Callable[..., T]) -> Callable[..., T]:
            @functools.wraps(func)
            def wrapper(*args, **kwargs) -> T:
                delay = self.base_delay
                last_result = None

                for attempt in range(retries + 1):
                    result = func(*args, **kwargs)
                    last_result = result

                    if not condition(result):
                        return result

                    if attempt < retries:
                        logger.warning(
                            f" {attempt + 1}/{retries}: {func.__name__}"
                        )
                        time.sleep(delay)

                        if self.exponential_backoff:
                            delay = min(delay * self.backoff_factor, self.max_delay)
                    else:
                        logger.warning(f": {func.__name__}")

                return last_result

            return wrapper

        return decorator

    def execute_with_retry(
        self,
        func: Callable[..., T],
        *args,
        exceptions: Union[type, tuple] = Exception,
        **kwargs,
    ) -> T:
        """
        

        Args:
            func: 
            *args: 
            exceptions: 
            **kwargs: 

        Returns:
            T: 
        """

        @self.retry_on_exception(exceptions)
        def wrapped():
            return func(*args, **kwargs)

        return wrapped()


@dataclass
class TestData:
    """
    
    
    """

    name: str
    description: str = ""
    input_data: Dict[str, Any] = field(default_factory=dict)
    expected_keywords: List[List[str]] = field(default_factory=list)
    expected_similarity: Optional[str] = None
    min_similarity: float = 0.6
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


class TestDataManager:
    """
    
    
    """

    def __init__(self):
        self._data_registry: Dict[str, TestData] = {}

    def register_data(self, data: TestData) -> None:
        """
        

        Args:
            data: 
        """
        self._data_registry[data.name] = data
        logger.info(f": {data.name}")

    def get_data(self, name: str) -> Optional[TestData]:
        """
        

        Args:
            name: 

        Returns:
            Optional[TestData]: 
        """
        return self._data_registry.get(name)

    def get_all_data(self) -> Dict[str, TestData]:
        """
        

        Returns:
            Dict[str, TestData]: 
        """
        return self._data_registry.copy()

    def get_data_by_tag(self, tag: str) -> List[TestData]:
        """
        

        Args:
            tag: 

        Returns:
            List[TestData]: 
        """
        return [data for data in self._data_registry.values() if tag in data.tags]

    def validate_data(self, data: TestData) -> bool:
        """
        

        Args:
            data: 

        Returns:
            bool: 
        """
        if not data.name:
            logger.error("")
            return False

        if not data.input_data:
            logger.warning(f" {data.name} ")

        return True


DEFAULT_TEST_DATA = {
    "user_xiaoming": TestData(
        name="user_xiaoming",
        description="",
        input_data={
            "message": "30",
        },
        expected_keywords=[
            ["", "", "30", ""],
        ],
        tags=["user", "basic"],
    ),
    "user_xiaohong": TestData(
        name="user_xiaohong",
        description="",
        input_data={
            "message": (
                "25"
                "1999815"
            ),
        },
        expected_keywords=[
            [""],
            ["1999", "8", "8/15"],
            ["", ""],
        ],
        tags=["user", "rich"],
    ),
    "fruit_cherry": TestData(
        name="fruit_cherry",
        description=" - ",
        input_data={
            "message": "",
        },
        expected_keywords=[
            [""],
            ["", ""],
        ],
        tags=["fruit", "drink"],
    ),
    "fruit_mango": TestData(
        name="fruit_mango",
        description=" - ",
        input_data={
            "message": "",
        },
        expected_keywords=[
            [""],
            ["", ""],
        ],
        tags=["fruit", "drink"],
    ),
    "fruit_strawberry": TestData(
        name="fruit_strawberry",
        description=" - ",
        input_data={
            "message": "",
        },
        expected_keywords=[
            [""],
            ["", ""],
        ],
        tags=["fruit", "drink"],
    ),
}


def get_default_data_manager() -> TestDataManager:
    """
    

    Returns:
        TestDataManager: 
    """
    manager = TestDataManager()
    for data in DEFAULT_TEST_DATA.values():
        manager.register_data(data)
    return manager
