from __future__ import annotations

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    ClientConnectedFrame,
    VADUserStartedSpeakingFrame,
    VADUserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import FramePushed
from pipecat.processors.frame_processor import FrameDirection, FrameProcessor

from voice_agent.cli import main
from voice_agent.latency import TranscriptLatencyObserver
from voice_agent.transcript import LATENCY_EVENT, TranscriptLogger, read_transcript


async def test_latency_observer_only_writes_user_turns(tmp_path):
    transcript = TranscriptLogger("test", log_dir=tmp_path)
    now = 100.0
    observer = TranscriptLatencyObserver(transcript, time_source=lambda: now)
    source = FrameProcessor()
    destination = FrameProcessor()

    async def push(frame, at):
        nonlocal now
        now = at
        await observer.on_push_frame(
            FramePushed(source, destination, frame, FrameDirection.DOWNSTREAM, 0)
        )

    await push(ClientConnectedFrame(), 100.0)
    await push(BotStartedSpeakingFrame(), 100.25)
    assert not transcript.path.exists()

    await push(VADUserStartedSpeakingFrame(), 101.0)
    await push(VADUserStoppedSpeakingFrame(stop_secs=0.25, timestamp=102.0), 102.0)
    await push(BotStartedSpeakingFrame(), 102.5)
    await push(BotStartedSpeakingFrame(), 103.0)
    await observer.cleanup()

    rows = read_transcript(transcript.path)
    assert len(rows) == 1
    assert rows[0]["event"] == LATENCY_EVENT
    assert rows[0]["seconds"] == 0.75
    assert "text" not in rows[0]


def test_latency_cli_averages_samples_across_sessions(tmp_path, capsys):
    first = TranscriptLogger("first", log_dir=tmp_path)
    second = TranscriptLogger("second", log_dir=tmp_path)
    first.write("assistant", "Xin chào", greeting=True)
    for seconds in range(1, 11):
        (first if seconds <= 3 else second).write_latency(seconds)

    assert main(["latency", str(first.path), str(second.path), str(first.path)]) == 0
    assert "Số lượt: 10 | TB: 5.500 s | p90: 9.000 s" in capsys.readouterr().out


def test_latency_cli_reports_transcript_without_measurements(tmp_path, capsys):
    transcript = TranscriptLogger("greeting", log_dir=tmp_path)
    transcript.write("assistant", "Xin chào", greeting=True)

    assert main(["latency", str(transcript.path)]) == 1
    assert "chưa có lượt hỏi đáp" in capsys.readouterr().err
