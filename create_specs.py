import librosa 
import librosa.display 
import matplotlib.pyplot as plt 
import numpy as np 
import os from pathlib 
import Path 
import json 
from dataclasses import dataclass, asdict

@dataclass
class SpectrogramConfig:
    n_fft: int = 2048
    window_length_ratio: float = 1.0
    hop_length_ratio: float = 0.25
    n_mels: int = 128
    top_db: float = 50.0
    f_min: float = 0.0
    f_max: float = 4000.0
    window: str = 'hann'
    figsize: tuple = (10, 4)
    y_axis: str = 'linear'
    cmap: str = 'magma'

class SpectrogramGenerator:
    def __init__(self, config: SpectrogramConfig):
        self.config = config

    def _save_plot(self, S_dB, sr, output_path, y_axis):
        plt.figure(figsize=self.config.figsize)
        librosa.display.specshow(S_dB, sr=sr, x_axis='time', y_axis=y_axis, cmap=self.config.cmap)
        plt.ylim(self.config.f_min, self.config.f_max)
        plt.axis('off')
        plt.savefig(output_path, bbox_inches='tight', pad_inches=0)
        plt.close()

    # def create_spectrogram_mel(self, audio_path, output_path):
    #     y, sr = librosa.load(audio_path)
    #     win_length = int(self.config.window_length_ratio * self.config.n_fft)
    #     hop_length = int(self.config.hop_length_ratio * win_length)
    #     S = librosa.feature.melspectrogram(y=y, sr=sr, n_fft=self.config.n_fft, 
    #                                        win_length=win_length, 
    #                                         hop_length=hop_length, 
    #                                         n_mels=self.config.n_mels, 
    #                                         window=self.config.window)
    #     S_dB = librosa.power_to_db(S, ref=np.max, top_db=self.config.top_db)
    #     self._save_plot(S_dB, sr, output_path, 'mel')

    def create_spectrogram(self, audio_path, output_path):
        y, sr = librosa.load(audio_path)
        win_length = int(self.config.window_length_ratio * self.config.n_fft)
        hop_length = int(self.config.hop_length_ratio * win_length)
        S = librosa.stft(y, n_fft=self.config.n_fft, 
                         win_length=win_length, 
                         hop_length=hop_length, 
                         window=self.config.window)
        S_dB = librosa.amplitude_to_db(np.abs(S), ref=np.max, top_db=self.config.top_db)
        self._save_plot(S_dB, sr, output_path, self.config.y_axis)

    def save_config(self, output_path):
        with open(output_path, 'w') as f:
            json.dump(asdict(self.config), f, indent=4)

def main():
    raw_data_dir = Path('data/raw/')
    processed_data_dir = Path('data/processed/')
    processed_data_dir.mkdir(parents=True, exist_ok=True)
    
    config = SpectrogramConfig()
    generator = SpectrogramGenerator(config)
    
    # Save configuration
    generator.save_config(processed_data_dir / 'spectrogram_config.json')
    
    for audio_file in raw_data_dir.rglob('*.wav'):
        print(f'Processing {audio_file.name}...')
        output_file = processed_data_dir / audio_file.relative_to(raw_data_dir).with_suffix('.png')
        output_file.parent.mkdir(parents=True, exist_ok=True)
        generator.create_spectrogram(audio_file, output_file)

if __name__ == "__main__":
    main()