import ollama
import sounddevice as sd
from faster_whisper import WhisperModel
from voxcpm import VoxCPM

ears = WhisperModel("small.en")
mouth = VoxCPM.from_pretrained("openbmb/VoxCPM2")
history = [{"role": "system", "content":
            "You are a funny, helpful assistant. "
            "Answer in two short sentences. No emojis."}]


def listen(seconds=5):
    print("Listening...")
    audio = sd.rec(int(seconds * 16000), samplerate=16000,
                   channels=1, dtype="float32")
    sd.wait()
    segments, _ = ears.transcribe(audio.flatten())
    return " ".join(s.text for s in segments).strip()


def speak(text):
    wav = mouth.generate(text="(calm, friendly female AI assistant)" + text)
    sd.play(wav, mouth.tts_model.sample_rate)
    sd.wait()


while True:
    you = listen()
    if not you:
        continue
    print("You:", you)
    if "goodbye" in you.lower():
        break
    history.append({"role": "user", "content": you})
    reply = ollama.chat(model="gemma3:4b", messages=history)
    answer = reply["message"]["content"]
    history.append({"role": "assistant", "content": answer})
    print("AI:", answer)
    speak(answer)
