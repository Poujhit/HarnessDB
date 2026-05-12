"""HarnessDB public package.

HarnessDB is a local-first, project-scoped context database for coding agents.
The public Python surface is intentionally small; users normally interact with
the ``harnessdb`` CLI and its local daemon.
"""

from harnessdb.project import Project, ProjectRegistry, init_project

__all__ = ["Project", "ProjectRegistry", "init_project"]
