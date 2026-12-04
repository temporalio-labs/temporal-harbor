"""Read the plugin's distribution name and root API from ``pyproject.toml``."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class PluginMeta:
    coordinate: str
    root_api: str

    @property
    def package_relpath(self) -> str:
        """Root API as a path relative to site-packages, e.g. ``temporalio/harbor``."""
        return self.root_api.replace(".", "/")


def load_plugin_meta(plugin_root: Path) -> PluginMeta:
    data = tomllib.loads((plugin_root / "pyproject.toml").read_text(encoding="utf-8"))
    return PluginMeta(
        coordinate=data["project"]["name"],
        root_api=data["tool"]["uv"]["build-backend"]["module-name"],
    )
