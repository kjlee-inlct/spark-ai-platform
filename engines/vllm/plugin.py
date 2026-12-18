"""Trusted, explicit vLLM plugin registration (synthetic support only)."""
from engines.registry import CONTRACT_VERSION, EnginePlugin, PluginState

from .adapter import VllmAdapter
from .extension import FAMILY, VERSION, validate_extension

PLUGIN = EnginePlugin(FAMILY, VERSION, 1, CONTRACT_VERSION, PluginState.ACTIVE,
                      validate_extension, VllmAdapter)
