from TTS.tts.configs.tacotron2_config import Tacotron2Config
from TTS.tts.models.tacotron2 import Tacotron2
from TTS.tts.datasets import load_tts_samples
from trainer import Trainer, TrainerArgs

# CONFIG
config = Tacotron2Config()

config.batch_size = 4
config.eval_batch_size = 4
config.num_loader_workers = 2

config.run_name = "konkani_tts"

config.datasets = [
    {
        "dataset_name": "konkani",
        "formatter": "ljspeech",
        "path": "dataset",
        "meta_file_train": "metadata_final.csv",
        "meta_file_val": "metadata_final.csv",
        "language": "hi",  # ✅ ADD THIS LINE
        "ignored_speakers": []
    }
]

# LOAD DATA
train_samples, eval_samples = load_tts_samples(
    config.datasets,
    eval_split=True
)

# MODEL
model = Tacotron2(config)

# TRAINER
trainer = Trainer(
    TrainerArgs(),
    config,
    output_path="training_output",
    model=model,
    train_samples=train_samples,
    eval_samples=eval_samples
)

# TRAIN
trainer.fit()