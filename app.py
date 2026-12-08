import streamlit as st
import torch
from demucs.api import Separator

st.set_page_config(page_title="Vocal Mixer", page_icon="🎤")
st.title("🎤 Vocal Mixer - FREE")
st.write("Song eka dila, Vocal / Music adu-wadi karala aluth song eka hadanna!")

uploaded = st.file_uploader("Song eka methanata danna (MP3 / WAV)", type=["mp3","wav"])

vocal_vol = st.slider("🎤 Vocal Volume", 0, 100, 100)
music_vol = st.slider("🎵 Music Volume", 0, 100, 100)

if st.button("🔥 Separate + Mix Karanna"):
    if uploaded is None:
        st.error("Mulin song ekak upload karanna!")
    else:
        with st.spinner("Separate karanawa... tikak inna..."):
            with open("input.mp3","wb") as f:
                f.write(uploaded.getbuffer())
            
            separator = Separator(model="htdemucs")
            origin, separated = separator.separate_audio_file("input.mp3")
            
            vocal = separated["vocals"]
            music = separated["drums"] + separated["bass"] + separated["other"]
            
            v_gain = vocal_vol / 100.0
            m_gain = music_vol / 100.0
            
            vocal_adj = vocal * v_gain
            music_adj = music * m_gain
            mixed = vocal_adj + music_adj
            
            separator.save_audio(vocal_adj, "vocal.wav", samplerate=separator.samplerate)
            separator.save_audio(music_adj, "music.wav", samplerate=separator.samplerate)
            separator.save_audio(mixed, "mixed_final.wav", samplerate=separator.samplerate)
        
        st.success("Done! ✅")
        st.audio("vocal.wav", format="audio/wav")
        st.audio("music.wav", format="audio/wav")
        st.audio("mixed_final.wav", format="audio/wav")
