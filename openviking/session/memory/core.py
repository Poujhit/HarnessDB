# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd.
# SPDX-License-Identifier: AGPL-3.0
"""
Extract Context Provider - 

 ExtractLoop  Provider 
1. SessionExtractContextProvider - 
2. ConsolidationExtractContextProvider - 
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List

from openviking.server.identity import RequestContext
from openviking.storage.viking_fs import VikingFS


class ExtractContextProvider(ABC):
    """Extract Context Provider """

    @abstractmethod
    def instruction(self) -> str:
        """
         - Provider  goalconversation 

        Returns:
            
        """
        pass

    @abstractmethod
    async def prefetch(
        self,
    ) -> List[Dict]:
        """
         prefetch

        Args:
            ctx: RequestContext
            viking_fs: VikingFS
            transaction_handle: 
            vlm: VLM 

        Returns:
             tool call messages 
        """
        pass

    @abstractmethod
    def get_tools(self) -> List[str]:
        """
        

        Returns:
            
        """
        pass

    @abstractmethod
    def get_memory_schemas(self, ctx: RequestContext) -> List[Any]:
        """
         memory schemas

        Args:
            ctx: RequestContext

        Returns:
             MemoryTypeSchema 
        """
        pass
