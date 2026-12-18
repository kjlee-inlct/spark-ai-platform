"""Explicit registration only. No global catalog changes or dynamic imports."""
from core.contracts.engine import EngineDescriptor, require
from engines.registry import CONTRACT_VERSION, EnginePlugin, PluginState

from .adapter import SGLangSyntheticAdapter
from .extension import FAMILY, validate_v1, validate_v2


def factory_v1(descriptor: EngineDescriptor) -> SGLangSyntheticAdapter:
    require(descriptor.adapter_version == "1", "SGLANG_SYNTHETIC_VERSION")
    return SGLangSyntheticAdapter(descriptor)


def factory_v2(descriptor: EngineDescriptor) -> SGLangSyntheticAdapter:
    require(descriptor.adapter_version == "2", "SGLANG_SYNTHETIC_VERSION")
    return SGLangSyntheticAdapter(descriptor)


PLUGIN_V1 = EnginePlugin(FAMILY, "1", 1, CONTRACT_VERSION, PluginState.ACTIVE,
                         validate_v1, factory_v1)
PLUGIN_V2 = EnginePlugin(FAMILY, "2", 1, CONTRACT_VERSION, PluginState.EXPERIMENTAL,
                         validate_v2, factory_v2)
