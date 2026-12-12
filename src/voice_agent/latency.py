"""Ghi độ trễ mỗi lượt hỏi đáp từ observer có sẵn của Pipecat."""

from __future__ import annotations

import math

from pipecat.observers.user_bot_latency_observer import UserBotLatencyObserver

from .transcript import TranscriptLogger


class TranscriptLatencyObserver(UserBotLatencyObserver):
    def __init__(self, transcript: TranscriptLogger, **kwargs):
        super().__init__(**kwargs)

        @self.event_handler("on_latency_measured")
        async def record_latency(observer, seconds: float):
            if math.isfinite(seconds) and seconds >= 0:
                transcript.write_latency(seconds)
