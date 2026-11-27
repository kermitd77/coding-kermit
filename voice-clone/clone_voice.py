from voxcpm import VoxCPM
import soundfile as sf

model = VoxCPM.from_pretrained("openbmb/VoxCPM2")
rate = model.tts_model.sample_rate

# 1. Voice design: describe a voice in brackets
wav = model.generate(
    text="(deep, calm movie trailer voice)"
         "In a world... where your computer talks back."
)
sf.write("design.wav", wav, rate)

# 2. Voice clone: 10 seconds of your voice
wav = model.generate(
    text="This is not me. This is my AI clone. Creepy, right?",
    reference_wav_path="my_voice.wav",
)
sf.write("clone.wav", wav, rate)

# 3. Clone + emotion
wav = model.generate(
    text="(whispering, very secretive)"
         "I also know what's in your browser history.",
    reference_wav_path="my_voice.wav",
)
sf.write("clone_whisper.wav", wav, rate)
