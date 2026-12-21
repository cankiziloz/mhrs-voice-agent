# MHRS Voice Agent

Öğrenme odaklı, Türkçe ve İngilizce sesli randevu sistemi prototipi.

## Phase 0: Live Turkish speech-to-text

Bu ilk prototip şu zinciri gösterir:

```text
Microphone -> Voice Activity Detection -> Turn Buffer -> Seda STT
```

`phase0/live_vad_to_seda.py` mikrofonu dinler. Konuşma bittikten sonra
yaklaşık 1.2 saniye sessizlik bekler; ardından tek kullanıcı turunu Seda'ya
gönderir ve metni terminale yazar.

## Phase 0 modules

- `audio_capture.py`: Mikrofondan küçük ses parçaları alır.
- `vad.py`: Silero VAD ile konuşmanın başlangıç ve bitişini bulur.
- `turn_buffer.py`: Bir kullanıcı turuna ait ses parçalarını birleştirir.
- `stt_seda.py`: Tamamlanan sesi Seda ile metne çevirir.
- `live_vad_to_seda.py`: Bu parçaları birbirine bağlar.

## Run the live demo

```bash
cd phase0
source .venv-vad/bin/activate
python live_vad_to_seda.py
```

This repository does not include virtual environments or recorded audio files.
