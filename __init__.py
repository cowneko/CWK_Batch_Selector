"""
@author: cowneko
@title: CWK Batch Selector
@nickname: CWK Batch Selector
@description: A ComfyUI custom node that pauses the workflow when a batch of images arrives, lets you pick which image(s) to keep, and then resumes. Press "Re-Generate" to re-run the upstream batch instead.
"""

from .cwk_batch_selector import CWKBatchSelector

VERSION = "1.0.0"
WEB_DIRECTORY = "./web"

NODE_CLASS_MAPPINGS = {
    "CWK Batch Selector": CWKBatchSelector,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "CWK Batch Selector": "CWK Batch Selector 🎯",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]