"""Runnable example: Design Principles and Patterns."""

from typing import Protocol
class Notifier(Protocol):
    def send(self, message: str) -> None: ...
class Alert:
    def __init__(self, notifier: Notifier): self.notifier = notifier
    def run(self): self.notifier.send('Attention')
