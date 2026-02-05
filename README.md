# Human Vocalization Dataset

This dataset contains a small collection of human vocalizations. It is intended for exploring audio classification tasks, particularly on spectrogram representations of different types of vocal sounds.

## Dataset Overview

The dataset includes two sets of recordings:
1. Baby Cry
    - Two groups of recordings:
        - Discomfort – e.g., bath cries
        - Pain – e.g., vaccination cries
    - Each group contains 20 recordings.
2. Nonverbal Vocalizations
    - Five groups of recordings based on the type of vocalization, not the emotion/context:
        - Cry
        - Scream
        - Laugh
        - Growl/Roar
        - Moans
    - Each group contains 20 recordings.
    - Example: The “Scream” group may include screams expressing terror, anger, or joy.

## Data Format

For each recording, the dataset includes:
- Raw audio files (e.g., .wav format)
- Spectrograms of the recordings

> Note: Existing spectrograms were originally generated manually in Audacity and are provided for reference only. For the course, students should generate spectrograms programmatically using the provided Python code, which allows flexible configuration and processing of more recordings efficiently.

## Python Code for Spectrograms

Python Code for Spectrograms

The dataset includes:
- `create_specs.py` – Batch processes all audio files and generates spectrogram images.
- `requirements.txt` – Lists the Python packages required to run the script.
- `spectrogram_config.json` – Contains the full spectrogram configuration used by the script.

### Spectrogram Configuration

The default configuration saved in spectrogram_config.json is tuned for human perceptual clarity, emphasizing visibility and interpretability of vocal features:
- FFT size – Determines frequency resolution.
- Hop length – Determines time resolution.
- Window type – Controls spectral leakage.
- Dynamic range – Set to 50 dB for strong visual contrast.
- Frequency range – Set to 0–4 kHz, optimized for human vocal sounds.

Students can modify this configuration in the JSON file to experiment with different spectrogram parameters (e.g., FFT size, hop length, window type, ).

### Usage
1.	Install dependencies using `pip install librosa numpy matplotlib` (recommended to use a virtual environment).
2.	Run `create_specs.py` to generate spectrogram images for all audio files. Note that the directories used in `main()` have to be modified.
3.	Use the generated spectrograms for classification tasks in your models.

## Folder Structure

Human vocalisations dataset/
├── Baby Cry/
│   ├── Discomfort Cries/
│   │   ├── audio1.wav
│   │   ├── audio1.png
│   │   └── ...
│   └── Pain Cries/
│       ├── audio1.wav
│       ├── audio1.png
│       └── ...
└── Adult Nonverbal Vocalisations/
    ├── Cry/
    │   ├── audio1.wav
    │   ├── audio1.png
    │   └── ...
    ├── Scream/
    ├── Laugh/
    ├── Growl_Roar/
    └── Moans/