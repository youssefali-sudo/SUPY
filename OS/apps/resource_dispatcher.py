"""Allowlisted in-process resource dispatcher for SUPY.

Only guard-issued AuthorizationTicket objects can reach registered handlers.
This is an integration seam, not a privileged OS service or IPC endpoint.
"""
from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any

from OS.apps.resource_guard import AuthorizationTicket

ResourceHandler = Callable[[AuthorizationTicket, Mapping[str, Any]], Any]


class ResourceDispatcher:
    """Dispatch explicitly registered resource/operation pairs; deny by default."""

    def __init__(self) -> None:
        self._handlers: dict[tuple[str, str], ResourceHandler] = {}

    def register(self, resource: str, operation: str, handler: ResourceHandler) -> None:
        if not isinstance(resource, str) or not resource.strip():
            raise ValueError("resource must be a non-empty string")
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("operation must be a non-empty string")
        if not callable(handler):
            raise TypeError("handler must be callable")
        key = (resource, operation)
        if key in self._handlers:
            raise ValueError("resource operation already registered")
        self._handlers[key] = handler

    def dispatch(self, ticket: AuthorizationTicket, payload: Mapping[str, Any]) -> Any:
        if not isinstance(ticket, AuthorizationTicket) or not ticket.is_guard_issued():
            raise PermissionError("a guard-issued authorization ticket is required")
        if not isinstance(payload, Mapping):
            raise TypeError("resource payload must be a mapping")
        handler = self._handlers.get((ticket.resource, ticket.operation))
        if handler is None:
            raise PermissionError("resource operation is not registered")
        return handler(ticket, payload)
