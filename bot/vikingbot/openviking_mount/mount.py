"""
OpenViking Filesystem Mount Module - Core Implementation

OpenViking
OpenViking
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from dataclasses import dataclass, field
from enum import Enum
import openviking as ov

from loguru import logger


class MountScope(Enum):
    """OpenViking"""

    RESOURCES = "resources"
    SESSION = "session"
    USER = "user"
    AGENT = "agent"
    ALL = "all"


@dataclass
class MountConfig:
    """"""

    mount_point: Path
    openviking_data_path: Path
    session_id: Optional[str] = None
    scope: MountScope = MountScope.RESOURCES
    auto_init: bool = True
    read_only: bool = False
    async_add_resource: bool = False


@dataclass
class FileInfo:
    """"""

    uri: str  # OpenViking URI
    name: str
    is_dir: bool
    size: int = 0
    modified_at: float = 0.0
    abstract: Optional[str] = None
    overview: Optional[str] = None


class OpenVikingMount:
    """
    OpenViking

    OpenViking
    """

    def __init__(self, config: MountConfig):
        """
        OpenViking

        Args:
            config: 
        """
        self.config = config
        self._client: Optional[ov.SyncOpenViking] = None
        self._initialized = False
        self._mount_point_created = False

        self._ensure_mount_point()

    def _ensure_mount_point(self) -> None:
        """"""
        if not self.config.mount_point.exists():
            self.config.mount_point.mkdir(parents=True, exist_ok=True)
            self._mount_point_created = True
            logger.info(f"Created mount point: {self.config.mount_point}")

    def initialize(self) -> None:
        """OpenViking"""
        if self._initialized:
            return

        if ov is None:
            raise ImportError("openviking module is not available")

        logger.info(f"Initializing OpenViking at: {self.config.openviking_data_path}")

        self._client = ov.SyncOpenViking(path=str(self.config.openviking_data_path))
        self._client.initialize()

        self._initialized = True
        logger.info("OpenViking initialized successfully")

    def _ensure_client(self) -> None:
        """"""
        if not self._initialized:
            if self.config.auto_init:
                self.initialize()
            else:
                raise RuntimeError("OpenViking client not initialized. Call initialize() first.")

    @property
    def client(self) -> Optional[ov.SyncOpenViking]:
        """OpenViking"""
        return self._client

    def _uri_to_path(self, uri: str) -> Path:
        """
        OpenViking URI

        Args:
            uri: OpenViking URI (e.g., viking://resources/path/to/file)

        Returns:
            
        """
        if uri.startswith("viking://"):
            uri = uri[len("viking://") :]

        parts = uri.split("/", 1)
        if len(parts) == 2:
            scope, rest = parts
        else:
            scope, rest = parts[0], ""

        if self.config.scope != MountScope.ALL:
            if scope != self.config.scope.value:
                pass

        return self.config.mount_point / scope / rest

    def _path_to_uri(self, path: Union[str, Path]) -> str:
        """
        OpenViking URI

        Args:
            path: 

        Returns:
            OpenViking URI
        """
        path = Path(path)

        try:
            rel_path = path.relative_to(self.config.mount_point)
        except ValueError:
            rel_path = path

        return f"viking://{rel_path}"

    def _get_scope_root_uri(self) -> str:
        """URI"""
        if self.config.scope == MountScope.ALL:
            return "viking://"
        return f"viking://{self.config.scope.value}"

    def list_dir(self, path: Union[str, Path]) -> List[FileInfo]:
        """
        

        Args:
            path: 

        Returns:
            
        """
        self._ensure_client()

        uri = self._path_to_uri(path)
        logger.debug(f"Listing directory: {uri}")

        try:
            items = self._client.ls(uri)
        except Exception as e:
            logger.warning(f"Failed to list {uri}: {e}")
            return []

        file_infos = []
        for item in items:
            if isinstance(item, dict):
                name = item.get("name", "")
                is_dir = item.get("is_dir", False)
                item_uri = item.get("uri", "")
            else:
                name = str(item)
                is_dir = False
                item_uri = f"{uri.rstrip('/')}/{name}"

            file_info = FileInfo(uri=item_uri, name=name, is_dir=is_dir)
            file_infos.append(file_info)

        return file_infos

    def read_file(self, path: Union[str, Path]) -> str:
        """
        

        Args:
            path: 

        Returns:
            
        """
        self._ensure_client()

        uri = self._path_to_uri(path)
        logger.debug(f"Reading file: {uri}")

        try:
            return self._client.read(uri)
        except Exception as e:
            logger.error(f"Failed to read {uri}: {e}")
            raise

    def write_file(self, path: Union[str, Path], content: str) -> None:
        """
        

        Args:
            path: 
            content: 
        """
        if self.config.read_only:
            raise PermissionError("Mount is read-only")

        self._ensure_client()

        logger.warning("Direct file write is limited in OpenViking. Using add_resource approach.")

        uri = self._path_to_uri(path)
        logger.debug(f"Writing file: {uri}")

        raise NotImplementedError("Direct file write requires special handling in OpenViking")

    def mkdir(self, path: Union[str, Path]) -> None:
        """
        

        Args:
            path: 
        """
        if self.config.read_only:
            raise PermissionError("Mount is read-only")

        self._ensure_client()

        uri = self._path_to_uri(path)
        logger.debug(f"Creating directory: {uri}")

        try:
            self._client.mkdir(uri)
        except Exception as e:
            logger.error(f"Failed to create directory {uri}: {e}")
            raise

    def delete(self, path: Union[str, Path], recursive: bool = False) -> None:
        """
        

        Args:
            path: 
            recursive: 
        """
        if self.config.read_only:
            raise PermissionError("Mount is read-only")

        self._ensure_client()

        uri = self._path_to_uri(path)
        logger.debug(f"Deleting: {uri} (recursive={recursive})")

        try:
            self._client.rm(uri, recursive=recursive)
        except Exception as e:
            logger.error(f"Failed to delete {uri}: {e}")
            raise

    def get_abstract(self, path: Union[str, Path]) -> Optional[str]:
        """
        /L0

        Args:
            path: 

        Returns:
            
        """
        self._ensure_client()

        uri = self._path_to_uri(path)
        logger.debug(f"Getting abstract for: {uri}")

        try:
            return self._client.abstract(uri)
        except Exception as e:
            logger.warning(f"Failed to get abstract for {uri}: {e}")
            return None

    def get_overview(self, path: Union[str, Path]) -> Optional[str]:
        """
        /L1

        Args:
            path: 

        Returns:
            
        """
        self._ensure_client()

        uri = self._path_to_uri(path)
        logger.debug(f"Getting overview for: {uri}")

        try:
            return self._client.overview(uri)
        except Exception as e:
            logger.warning(f"Failed to get overview for {uri}: {e}")
            return None

    def search(self, query: str, target_path: Optional[Union[str, Path]] = None) -> List[FileInfo]:
        """
        

        Args:
            query: 
            target_path: 

        Returns:
            
        """
        self._ensure_client()

        target_uri = self._get_scope_root_uri()
        if target_path:
            target_uri = self._path_to_uri(target_path)

        logger.debug(f"Searching: '{query}' in {target_uri}")

        try:
            results = self._client.find(query, target_uri=target_uri)

            file_infos = []
            for r in results.resources:
                file_info = FileInfo(
                    uri=r.uri,
                    name=Path(r.uri).name,
                    is_dir=False,
                )
                if hasattr(r, "score"):
                    setattr(file_info, "score", r.score)
                file_infos.append(file_info)

            return file_infos
        except Exception as e:
            logger.error(f"Search failed: {e}")
            return []

    def add_resource(
        self,
        source_path: Union[str, Path],
        target_path: Optional[Union[str, Path]] = None,
        wait: bool = True,
    ) -> str:
        """
        OpenViking

        Args:
            source_path: /
            target_path: OpenViking
            wait: 

        Returns:
            URI
        """
        if self.config.read_only:
            raise PermissionError("Mount is read-only")

        self._ensure_client()

        target_uri = None
        if target_path:
            target_uri = self._path_to_uri(target_path)

        logger.debug(f"Adding resource: {source_path} -> {target_uri} (wait={wait})")

        try:
            result = self._client.add_resource(path=str(source_path), target=target_uri, wait=wait)
            return result.get("root_uri", "")
        except Exception as e:
            logger.error(f"Failed to add resource: {e}")
            raise

    def sync_to_disk(self, path: Optional[Union[str, Path]] = None) -> None:
        """
        OpenViking

        
        

        Args:
            path: None
        """
        self._ensure_client()

        root_uri = self._get_scope_root_uri()
        if path:
            root_uri = self._path_to_uri(path)

        logger.info(f"Syncing {root_uri} to disk...")

        self._sync_recursive(root_uri, self.config.mount_point)

    def _sync_recursive(self, uri: str, local_path: Path) -> None:
        """"""
        try:
            items = self._client.ls(uri)

            local_path.mkdir(parents=True, exist_ok=True)

            for item in items:
                if isinstance(item, dict):
                    name = item.get("name", "")
                    is_dir = item.get("is_dir", False)
                    item_uri = item.get("uri", f"{uri.rstrip('/')}/{name}")
                else:
                    name = str(item)
                    is_dir = False
                    item_uri = f"{uri.rstrip('/')}/{name}"

                item_local_path = local_path / name

                if is_dir:
                    self._sync_recursive(item_uri, item_local_path)
                else:
                    try:
                        content = self._client.read(item_uri)
                        item_local_path.write_text(content)
                        logger.debug(f"Synced: {item_uri} -> {item_local_path}")
                    except Exception as e:
                        logger.warning(f"Failed to sync {item_uri}: {e}")

        except Exception as e:
            logger.warning(f"Failed to sync {uri}: {e}")

    def close(self) -> None:
        """"""
        if self._client and self._initialized:
            try:
                self._client.close()
                logger.info("OpenViking client closed")
            except Exception as e:
                logger.warning(f"Error closing client: {e}")

        self._initialized = False
        self._client = None

    def __enter__(self) -> "OpenVikingMount":
        """"""
        if self.config.auto_init:
            self.initialize()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """"""
        self.close()
