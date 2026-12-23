import base64
import os
import tempfile
import wave
from io import BytesIO

import numpy as np
import streamlit as st


_RECOGNITION_LANGUAGES = {
    'English': 'en',
    'Hindi': 'hi',
    'Telugu': 'te',
}
_SPEECH_MODELS = {
    'English': 'facebook/mms-tts-eng',
    'Hindi': 'facebook/mms-tts-hin',
    'Telugu': 'facebook/mms-tts-tel',
}


@st.cache_resource
def _load_transcriber():
    from faster_whisper import WhisperModel

    return WhisperModel('base', device='cpu', compute_type='int8')


@st.cache_resource
def _load_speech_model(language):
    import torch
    from transformers import AutoTokenizer, VitsModel

    model_name = _SPEECH_MODELS[language]
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = VitsModel.from_pretrained(model_name)
    model.eval()
    return model, tokenizer, torch


def transcribe_audio(audio_bytes, language):
    if not audio_bytes:
        raise ValueError('No recorded audio was received.')
    if language not in _RECOGNITION_LANGUAGES:
        raise ValueError('Unsupported speech recognition language: {}'.format(language))

    audio_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix='.webm', delete=False) as audio_file:
            audio_file.write(audio_bytes)
            audio_path = audio_file.name

        model = _load_transcriber()
        segments, _ = model.transcribe(
            audio_path,
            language=_RECOGNITION_LANGUAGES[language],
            beam_size=1,
            vad_filter=False,
        )
        transcript = ' '.join(segment.text.strip() for segment in segments).strip()
    finally:
        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)

    if not transcript:
        raise ValueError('No speech was recognized. Please try again.')
    return transcript


def synthesize_speech(text, language):
    if not text.strip():
        raise ValueError('Cannot synthesize empty speech text.')
    if language not in _SPEECH_MODELS:
        raise ValueError('Unsupported text-to-speech language: {}'.format(language))

    model, tokenizer, torch = _load_speech_model(language)
    inputs = tokenizer(text, return_tensors='pt')
    with torch.inference_mode():
        waveform = model(**inputs).waveform[0].cpu().numpy()

    pcm = np.clip(waveform, -1.0, 1.0)
    pcm = (pcm * 32767).astype(np.int16)
    audio_buffer = BytesIO()
    with wave.open(audio_buffer, 'wb') as audio_file:
        audio_file.setnchannels(1)
        audio_file.setsampwidth(2)
        audio_file.setframerate(model.config.sampling_rate)
        audio_file.writeframes(pcm.tobytes())
    return base64.b64encode(audio_buffer.getvalue()).decode('ascii')
