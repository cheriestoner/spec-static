# Human vocalisation dataset with spectrogram generator

## Planned dataset structure:
voice library/
├── data/                    # Ignored by git
│   ├── raw/                 # Original audio files (e.g., .wav, .mp3)
│   │   ├── laughter/
│   │   ├── cries/
│   │   ├── moanings/
│   │   └── ...
│   └── processed/           # Generated static spectrograms
│       ├── laughter/
│   │   ├── cries/
│   │   ├── moanings/
│   │   └── ...
├── scripts/                 # Python scripts
│   └── generate_specs.py
├── venv/                    # Virtual environment (ignored by git)
├── spectrogram_config.json  # Spectrogram configuration
├── requirements.txt         # List of dependencies
└── README.md                # Project documentation


## Spectrogram configuration
The goal is to obtain something pretty and informative (good contrasts, good visibility on nonlinear phenomena, good colors, etc.). 

Conventional config:
- Scale: linear
- Frequency range: 0-4kHz (for human vocalisation), 0-8kHz (for birds)
- Dynamic range: 50dB


## Python environment setup
`python -m venv venv`
`pip install -r requirements.txt`

### Usage
source venv/bin/activate
python create_specs.py