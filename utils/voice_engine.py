"""Local speech-to-text, text-to-speech and answer matching."""
import io
import unicodedata
import wave

import streamlit as st

from utils.voice_content import LANG_CODE

TTS_MODELS = {"English": "facebook/mms-tts-eng", "Hindi": "facebook/mms-tts-hin", "Telugu": "facebook/mms-tts-tel"}


def _clean(text):
    text = unicodedata.normalize("NFC", text.lower()).replace("\u0901", "\u0902")
    # Drop punctuation only; Indian vowel signs must stay.
    return " ".join("".join(" " if unicodedata.category(c)[0] in "PS" else c for c in text).split())


def match_answer(text, question, language):
    """Return the option value, or None if nothing or more than one thing was said."""
    said = _clean(text)
    tokens = said.split()
    hits = []
    for option in question["options"]:
        for word in map(_clean, option[language]):
            if " " in word:
                found = word in said
            elif word.isascii() or option.get("exact"):
                found = word in tokens
            else:  # Hindi/Telugu words often carry endings, e.g. వరి -> వరిని
                found = any(t.startswith(word) for t in tokens)
            if found:
                hits.append((word, option["value"]))
    # "మొక్క జొన్న" (maize) also contains "జొన్న" (sorghum): the longer match wins.
    values = {v for w, v in hits if not any(w != other and w in other for other, _ in hits)}
    return values.pop() if len(values) == 1 else None


@st.cache_resource(show_spinner=False)
def _stt_model():
    from faster_whisper import WhisperModel
    return WhisperModel("small", device="cpu", compute_type="int8")


@st.cache_resource(show_spinner=False)
def _tts_model(language):
    from transformers import AutoTokenizer, VitsModel
    name = TTS_MODELS[language]
    return AutoTokenizer.from_pretrained(name), VitsModel.from_pretrained(name).eval()


def transcribe(audio_bytes, language, question):
    hint = ", ".join(o[language][0] for o in question["options"])
    segments, _ = _stt_model().transcribe(
        io.BytesIO(audio_bytes), language=LANG_CODE[language], initial_prompt=hint,
        vad_filter=True, beam_size=5, condition_on_previous_text=False,
    )
    return " ".join(s.text for s in segments).strip()


@st.cache_data(show_spinner=False, max_entries=200)
def speak(sentences, language):
    """sentences: tuple of strings. Returns one WAV file as bytes."""
    import numpy as np
    import torch

    tokenizer, model = _tts_model(language)
    rate = model.config.sampling_rate
    pause = np.zeros(int(rate * 0.4), dtype=np.float32)
    parts = []
    for sentence in sentences:
        inputs = tokenizer(sentence, return_tensors="pt")
        with torch.no_grad():
            parts += [model(**inputs).waveform[0].numpy(), pause]
    pcm = (np.clip(np.concatenate(parts), -1, 1) * 32767).astype("<i2")
    out = io.BytesIO()
    with wave.open(out, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(pcm.tobytes())
    return out.getvalue()
