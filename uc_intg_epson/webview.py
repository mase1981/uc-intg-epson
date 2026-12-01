"""Epson projector web view entity (opt-in) - the projector's Web Control page."""

from __future__ import annotations

from ucapi import webview
from ucapi_framework import WebViewEntity

from uc_intg_epson.config import EpsonConfig


def create_webviews(device_config: EpsonConfig, device) -> list[WebViewEntity]:
    if not device_config.use_webview:
        return []
    return [
        WebViewEntity(
            f"webview.{device_config.identifier}.web_control",
            f"{device_config.name} Web Control",
            options={webview.Options.URL: f"http://{device_config.host}"},
            icon="uc:globe",
        )
    ]
