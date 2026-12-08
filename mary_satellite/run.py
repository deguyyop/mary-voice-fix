"""Start linux-voice-assistant with the options set in Home Assistant."""
import json
import os

with open("/data/options.json", encoding="utf-8") as f:
    o = json.load(f)

args = ["/app/.venv/bin/python", "-m", "linux_voice_assistant",
        "--preferences-file", "/share/mary_satellite/preferences.json",
        "--wake-model", o.get("wake_model") or "okay_nabu",
        "--continue-conversation-delay", str(o.get("continue_conversation_delay", 0.5)),
        "--enable-continue-conversation-sound", "1" if o.get("enable_continue_conversation_sound") else "0"]
if o.get("name"):
    args += ["--name", o["name"]]
if o.get("audio_input_device"):
    args += ["--audio-input-device", o["audio_input_device"]]
if o.get("audio_output_device"):
    args += ["--audio-output-device", o["audio_output_device"]]
# Empty wakeup_sound = no ding. Otherwise a file in /app/sounds or a full path.
ws = o.get("wakeup_sound") or ""
if ws and not ws.startswith("/"):
    ws = "/app/sounds/" + ws
args += ["--wakeup-sound", ws]
if o.get("listen_during_wake_sound"):
    args.append("--listen-during-wake-sound")
if o.get("enable_thinking_sound"):
    args.append("--enable-thinking-sound")
if o.get("debug_logging"):
    args.append("--debug")

os.makedirs("/share/mary_satellite", exist_ok=True)
os.chdir("/app")
print("Starting:", " ".join(args), flush=True)
os.execv(args[0], args)
