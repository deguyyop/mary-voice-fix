"""Mary fixes for linux-voice-assistant 1.1.x in the Home Assistant app.

1. Backport of LVA #656: send audio settings so HA 2026.12+ doesn't mute the mic.
2. Turn off mpv's ytdl hook: without yt-dlp in the image it makes every http
   TTS URL fail ("Playback failed: [ytdl_hook]"), so the assistant never speaks.
"""
import pathlib, sys, linux_voice_assistant

pkg = pathlib.Path(linux_voice_assistant.__file__).parent

# --- 1. audio settings -------------------------------------------------------
p = pkg / "satellite.py"
s = p.read_text()
if "_MHL_AUDIO_SETTINGS" not in s:
    old = "VoiceAssistantRequest(start=True, wake_word_phrase="
    n = s.count(old)
    if n == 0:
        sys.exit("patch 1 target not found")
    s = s.replace(old, "VoiceAssistantRequest(start=True, audio_settings=_MHL_AUDIO_SETTINGS(), wake_word_phrase=")
    s += (
        "\n\ndef _MHL_AUDIO_SETTINGS():\n"
        "    from aioesphomeapi.api_pb2 import VoiceAssistantAudioSettings  # type: ignore[attr-defined]\n"
        "    return VoiceAssistantAudioSettings(noise_suppression_level=0, auto_gain=0, volume_multiplier=1.0)\n"
    )
    p.write_text(s)
    print(f"patch 1: {n} pipeline start requests")

# --- 2. mpv without ytdl -----------------------------------------------------
p = pkg / "player" / "libmpv.py"
s = p.read_text()
if "ytdl=False" not in s:
    old = "mpv.MPV(\n"
    if old not in s:
        sys.exit("patch 2 target not found")
    s = s.replace(old, "mpv.MPV(\n            ytdl=False,\n", 1)
    p.write_text(s)
    print("patch 2: mpv ytdl off")
