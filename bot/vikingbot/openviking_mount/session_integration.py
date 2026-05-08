"""
OpenViking FUSE 

 workspace/{session}/  OpenViking
sessionworkspace
"""

from __future__ import annotations

import sys
import asyncio
import shutil
from pathlib import Path
from typing import Dict, Optional, Any

from loguru import logger

from vikingbot.utils.helpers import get_workspace_path

from .mount import OpenVikingMount, MountConfig, MountScope
from .viking_fuse import mount_fuse, FUSEMountManager, FUSE_AVAILABLE


class SessionOpenVikingManager:
    """
     OpenViking 

     OpenViking sessionworkspace
    """

    def __init__(self, base_workspace: Optional[Path] = None):
        """
        

        Args:
            base_workspace: 
        """
        if base_workspace is None:
            base_workspace = get_workspace_path()

        self.base_workspace = base_workspace
        self.base_workspace.mkdir(parents=True, exist_ok=True)

        self._session_mounts: Dict[str, Dict[str, Any]] = {}

        self._fuse_manager = FUSEMountManager() if FUSE_AVAILABLE else None

        logger.info(f"SessionOpenVikingManager initialized")
        logger.info(f"  Base workspace: {self.base_workspace}")
        logger.info(f"  FUSE available: {FUSE_AVAILABLE}")

    def get_session_workspace(self, session_key: str) -> Path:
        """
        

        Args:
            session_key: 

        Returns:
            : {workspace}/.vikingbot/workspace/{session}/
        """
        safe_session_key = session_key.replace(":", "__")
        return self.base_workspace / safe_session_key

    def get_session_ov_data_path(self, session_key: str) -> Path:
        """
         OpenViking workspace

        Args:
            session_key: 

        Returns:
            : {workspace}/{session}/.ov_data/
        """
        return self.get_session_workspace(session_key) / ".ov_data"

    def mount_for_session(
        self, session_key: str, use_fuse: bool = True, background: bool = True
    ) -> bool:
        """
         OpenViking

        Args:
            session_key: 
            use_fuse:  FUSE
            background: FUSE 

        Returns:
            
        """
        if session_key in self._session_mounts:
            logger.debug(f"Session {session_key} already mounted")
            return True

        session_workspace = self.get_session_workspace(session_key)
        ov_data_path = self.get_session_ov_data_path(session_key)

        session_workspace.mkdir(parents=True, exist_ok=True)
        ov_data_path.mkdir(parents=True, exist_ok=True)

        mount_info = {
            "session_key": session_key,
            "session_workspace": session_workspace,
            "ov_data_path": ov_data_path,
            "use_fuse": use_fuse and FUSE_AVAILABLE,
            "fuse_mount_id": None,
            "api_mount": None,
        }

        try:
            if use_fuse and FUSE_AVAILABLE and self._fuse_manager:
                logger.info(f"Mounting OpenViking via FUSE for session {session_key}")
                logger.info(f"  Mount path: {session_workspace}")

                config = MountConfig(
                    mount_point=session_workspace,
                    openviking_data_path=ov_data_path,
                    session_id=session_key,
                    scope=MountScope.SESSION,
                    auto_init=True,
                    read_only=False,
                )

                fuse_mount_id = f"session_{session_key.replace(':', '_')}"
                mount_info["fuse_mount_id"] = fuse_mount_id

                if background:
                    self._fuse_manager.mount(fuse_mount_id, config, background=True)
                else:
                    mount_fuse(config, foreground=True)

                logger.info(f" FUSE mounted for session {session_key}")

            else:
                logger.info(f"Mounting OpenViking via API for session {session_key}")
                logger.info(f"  Session workspace: {session_workspace}")

                config = MountConfig(
                    mount_point=session_workspace,
                    openviking_data_path=ov_data_path,
                    session_id=session_key,
                    scope=MountScope.SESSION,
                    auto_init=True,
                    read_only=False,
                )

                api_mount = OpenVikingMount(config)
                api_mount.initialize()
                mount_info["api_mount"] = api_mount

                logger.info(f" API mounted for session {session_key}")

            self._session_mounts[session_key] = mount_info
            return True

        except Exception as e:
            logger.error(f"Failed to mount for session {session_key}: {e}")
            import traceback

            traceback.print_exc()
            return False

    def delete_session_workspace(self, session_key: str) -> bool:
        """
        workspace

        Args:
            session_key: 

        Returns:
            
        """
        logger.info(f"Deleting session workspace and cleaning up mount: {session_key}")

        unmount_success = self.unmount_for_session(session_key)

        session_workspace = self.get_session_workspace(session_key)
        if session_workspace.exists():
            try:
                shutil.rmtree(session_workspace)
                logger.info(f" Deleted session workspace: {session_workspace}")
                return unmount_success
            except Exception as e:
                logger.error(f"Failed to delete session workspace: {e}")
                return False

        return unmount_success

    def unmount_for_session(self, session_key: str) -> bool:
        """
         OpenViking

        Args:
            session_key: 

        Returns:
            
        """
        if session_key not in self._session_mounts:
            return True

        mount_info = self._session_mounts.pop(session_key)

        try:
            if mount_info.get("fuse_mount_id") and self._fuse_manager:
                logger.info(f"Unmounting FUSE for session {session_key}")
                self._fuse_manager.unmount(mount_info["fuse_mount_id"])

            if mount_info.get("api_mount"):
                logger.info(f"Closing API mount for session {session_key}")
                mount_info["api_mount"].close()

            logger.info(f" Unmounted for session {session_key}")
            return True

        except Exception as e:
            logger.error(f"Failed to unmount for session {session_key}: {e}")
            return False

    def is_mounted(self, session_key: str) -> bool:
        """"""
        return session_key in self._session_mounts

    def is_workspace_exists(self, session_key: str) -> bool:
        """
        workspace

        Args:
            session_key: 

        Returns:
            workspace
        """
        workspace = self.get_session_workspace(session_key)
        return workspace.exists()

    def cleanup_orphaned_mounts(self) -> int:
        """
        workspace

        Returns:
            
        """
        cleaned_count = 0
        session_keys = list(self._session_mounts.keys())

        for session_key in session_keys:
            if not self.is_workspace_exists(session_key):
                logger.warning(
                    f"Found orphaned mount for {session_key} - workspace deleted externally"
                )
                self.unmount_for_session(session_key)
                cleaned_count += 1

        if cleaned_count > 0:
            logger.info(f"Cleaned up {cleaned_count} orphaned mounts")

        return cleaned_count

    def get_api_mount(self, session_key: str) -> Optional[OpenVikingMount]:
        """
         API workspace

        Args:
            session_key: 

        Returns:
            OpenVikingMount 
        """
        if session_key not in self._session_mounts:
            return None

        if not self.is_workspace_exists(session_key):
            logger.warning(f"Workspace for {session_key} not found, cleaning up mount")
            self.unmount_for_session(session_key)
            return None

        mount_info = self._session_mounts[session_key]

        if mount_info.get("api_mount"):
            return mount_info["api_mount"]

        session_workspace = mount_info["session_workspace"]
        ov_data_path = mount_info["ov_data_path"]

        config = MountConfig(
            mount_point=session_workspace,
            openviking_data_path=ov_data_path,
            session_id=session_key,
            scope=MountScope.SESSION,
            auto_init=True,
            read_only=False,
        )

        api_mount = OpenVikingMount(config)
        api_mount.initialize()
        mount_info["api_mount"] = api_mount

        return api_mount

    def unmount_all(self) -> None:
        """"""
        session_keys = list(self._session_mounts.keys())
        for session_key in session_keys:
            self.unmount_for_session(session_key)

    async def cleanup(self) -> None:
        """"""
        self.cleanup_orphaned_mounts()
        self.unmount_all()


_global_ov_session_manager: Optional[SessionOpenVikingManager] = None


def get_session_ov_manager(base_workspace: Optional[Path] = None) -> SessionOpenVikingManager:
    """
     OpenViking 

    Args:
        base_workspace: 

    Returns:
        SessionOpenVikingManager 
    """
    global _global_ov_session_manager
    if _global_ov_session_manager is None:
        _global_ov_session_manager = SessionOpenVikingManager(base_workspace=base_workspace)
    return _global_ov_session_manager
