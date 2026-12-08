"""Cloud Run deployment package for Photosphere v3 SSR."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from photosphere.deploy.command import deploy_command
    from photosphere.deploy.deployer import (
        DEFAULT_SSR_IMAGE,
        CloudRunDeployer,
        DeployError,
        DeployOptions,
        DeployResult,
    )

__all__ = [
    "CloudRunDeployer",
    "DEFAULT_SSR_IMAGE",
    "DeployError",
    "DeployOptions",
    "DeployResult",
    "deploy_command",
]

_LAZY_IMPORTS: dict[str, tuple[str, str]] = {
    "CloudRunDeployer": ("photosphere.deploy.deployer", "CloudRunDeployer"),
    "DEFAULT_SSR_IMAGE": ("photosphere.deploy.deployer", "DEFAULT_SSR_IMAGE"),
    "DeployError": ("photosphere.deploy.deployer", "DeployError"),
    "DeployOptions": ("photosphere.deploy.deployer", "DeployOptions"),
    "DeployResult": ("photosphere.deploy.deployer", "DeployResult"),
    "deploy_command": ("photosphere.deploy.command", "deploy_command"),
}


def __getattr__(name: str) -> Any:
    target = _LAZY_IMPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attr_name = target
    module = __import__(module_name, fromlist=[attr_name])
    return getattr(module, attr_name)
