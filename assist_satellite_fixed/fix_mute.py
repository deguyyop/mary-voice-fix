"""Backport of LVA #656 for 1.1.x: send audio settings so HA 2026.12+ doesn't mute the mic."""
import pathlib, sys, linux_voice_assistant
p = pathlib.Path(linux_voice_assistant.__file__).parent / "satellite.py"
s = p.read_text()
if "_MHL_AUDIO_SETTINGS" in s:
    print("already patched"); sys.exit(0)
old = "VoiceAssistantRequest(start=True, wake_word_phrase="
n = s.count(old)
if n == 0:
    sys.exit("patch target not found")
s = s.replace(old, "VoiceAssistantRequest(start=True, audio_settings=_MHL_AUDIO_SETTINGS(), wake_word_phrase=")
s += (
    "\n\ndef _MHL_AUDIO_SETTINGS():\n"
    "    from aioesphomeapi.api_pb2 import VoiceAssistantAudioSettings  # type: ignore[attr-defined]\n"
    "    return VoiceAssistantAudioSettings(noise_suppression_level=0, auto_gain=0, volume_multiplier=1.0)\n"
)
p.write_text(s)
print(f"patched {n} pipeline start requests")
