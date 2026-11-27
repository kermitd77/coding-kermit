# Offline Talking AI Assistant in Python

Listens (faster-whisper), thinks (Ollama, Gemma 3) and talks back (VoxCPM2), fully offline, in 40 lines.

Video: Offline Jarvis in Python (Coding Kermit on YouTube)

## Run it
Needs an Nvidia GPU and Ollama (ollama.com).
```
pip install faster-whisper ollama sounddevice voxcpm
ollama pull gemma3:4b
python talk.py
```

Say "goodbye" to stop.
