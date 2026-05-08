"""
OpenViking Mount Manager

OpenViking
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass, field

from loguru import logger

from vikingbot.utils.helpers import get_mounts_path, get_bot_data_path
from .mount import OpenVikingMount, MountConfig, MountScope


@dataclass
class MountPoint:
    """"""

    id: str
    config: MountConfig
    mount: OpenVikingMount
    active: bool = True


class OpenVikingMountManager:
    """
    OpenViking

    
    """

    def __init__(self, base_mount_dir: Optional[Path] = None):
        """
        

        Args:
            base_mount_dir: 
        """
        if base_mount_dir is None:
            base_mount_dir = get_mounts_path()

        self.base_mount_dir = base_mount_dir
        self._mounts: Dict[str, MountPoint] = {}

        self.base_mount_dir.mkdir(parents=True, exist_ok=True)

    def create_mount(
        self,
        mount_id: str,
        openviking_data_path: Path,
        scope: MountScope = MountScope.RESOURCES,
        session_id: Optional[str] = None,
        read_only: bool = False,
    ) -> OpenVikingMount:
        """
        

        Args:
            mount_id: 
            openviking_data_path: OpenViking
            scope: 
            session_id: IDsession
            read_only: 

        Returns:
            OpenVikingMount
        """
        if mount_id in self._mounts:
            raise ValueError(f"Mount with id '{mount_id}' already exists")

        mount_point = self.base_mount_dir / mount_id

        config = MountConfig(
            mount_point=mount_point,
            openviking_data_path=openviking_data_path,
            session_id=session_id,
            scope=scope,
            auto_init=True,
            read_only=read_only,
        )

        mount = OpenVikingMount(config)

        mount.initialize()

        mount_point_info = MountPoint(id=mount_id, config=config, mount=mount, active=True)

        self._mounts[mount_id] = mount_point_info
        logger.info(f"Created mount: {mount_id} at {mount_point}")

        return mount

    def get_mount(self, mount_id: str) -> Optional[OpenVikingMount]:
        """
        

        Args:
            mount_id: ID

        Returns:
            OpenVikingMountNone
        """
        mount_point = self._mounts.get(mount_id)
        if mount_point and mount_point.active:
            return mount_point.mount
        return None

    def list_mounts(self) -> List[Dict]:
        """
        

        Returns:
            
        """
        mounts_info = []
        for mount_id, mount_point in self._mounts.items():
            mounts_info.append(
                {
                    "id": mount_id,
                    "mount_point": str(mount_point.config.mount_point),
                    "openviking_path": str(mount_point.config.openviking_data_path),
                    "scope": mount_point.config.scope.value,
                    "session_id": mount_point.config.session_id,
                    "active": mount_point.active,
                    "read_only": mount_point.config.read_only,
                }
            )
        return mounts_info

    def remove_mount(self, mount_id: str, cleanup: bool = False) -> None:
        """
        

        Args:
            mount_id: ID
            cleanup: 
        """
        mount_point = self._mounts.pop(mount_id, None)
        if mount_point:
            try:
                mount_point.mount.close()
            except Exception as e:
                logger.warning(f"Error closing mount {mount_id}: {e}")

            mount_point.active = False

            if cleanup and mount_point.config.mount_point.exists():
                try:
                    import shutil

                    shutil.rmtree(mount_point.config.mount_point)
                    logger.info(f"Cleaned up mount point: {mount_point.config.mount_point}")
                except Exception as e:
                    logger.warning(f"Error cleaning up mount point: {e}")

            logger.info(f"Removed mount: {mount_id}")

    def remove_all(self, cleanup: bool = False) -> None:
        """
        

        Args:
            cleanup: 
        """
        mount_ids = list(self._mounts.keys())
        for mount_id in mount_ids:
            self.remove_mount(mount_id, cleanup=cleanup)

    def create_session_mount(
        self, session_id: str, openviking_data_path: Path, read_only: bool = False
    ) -> OpenVikingMount:
        """
        

        Args:
            session_id: ID
            openviking_data_path: OpenViking
            read_only: 

        Returns:
            OpenVikingMount
        """
        mount_id = f"session_{session_id}"
        return self.create_mount(
            mount_id=mount_id,
            openviking_data_path=openviking_data_path,
            scope=MountScope.SESSION,
            session_id=session_id,
            read_only=read_only,
        )

    def create_resources_mount(
        self,
        mount_id: str = "resources",
        openviking_data_path: Optional[Path] = None,
        read_only: bool = False,
    ) -> OpenVikingMount:
        """
        

        Args:
            mount_id: ID
            openviking_data_path: OpenViking
            read_only: 

        Returns:
            OpenVikingMount
        """
        if openviking_data_path is None:
            openviking_data_path = get_bot_data_path() / "ov_data"

        return self.create_mount(
            mount_id=mount_id,
            openviking_data_path=openviking_data_path,
            scope=MountScope.RESOURCES,
            read_only=read_only,
        )

    def __enter__(self) -> "OpenVikingMountManager":
        """"""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """"""
        self.remove_all(cleanup=False)


_global_manager: Optional[OpenVikingMountManager] = None


def get_mount_manager(base_mount_dir: Optional[Path] = None) -> OpenVikingMountManager:
    """
    

    Args:
        base_mount_dir: 

    Returns:
        OpenVikingMountManager
    """
    global _global_manager
    if _global_manager is None:
        _global_manager = OpenVikingMountManager(base_mount_dir=base_mount_dir)
    return _global_manager
