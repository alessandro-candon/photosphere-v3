"""Portable GCP and Firebase bootstrap package for Photosphere v3."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from photosphere.init.command import init_command
    from photosphere.init.provisioner import BootstrapOptions, BootstrapProvisioner

__all__ = [
    "BootstrapOptions",
    "BootstrapProvisioner",
    "init_command",
]

_LAZY_IMPORTS: dict[str, tuple[str, str]] = {
    "BootstrapOptions": ("photosphere.init.provisioner", "BootstrapOptions"),
    "BootstrapProvisioner": ("photosphere.init.provisioner", "BootstrapProvisioner"),
    "init_command": ("photosphere.init.command", "init_command"),
}


def __getattr__(name: str) -> Any:
    target = _LAZY_IMPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attr_name = target
    module = __import__(module_name, fromlist=[attr_name])
    return getattr(module, attr_name)
