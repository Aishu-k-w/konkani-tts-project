from TTS.tts.configs.tacotron2_config import Tacotron2Config
from TTS.tts.models.tacotron2 import Tacotron2
from TTS.tts.datasets import load_tts_samples
from trainer import Trainer, TrainerArgs

config = Tacotron2Config()

config.batch_size = 4
config.eval_batch_size = 4
config.num_loader_workers = 2

config.run_name = "konkani_tts"

config.datasets = [
    {
        "formatter": "ljspeech",
        "path": "dataset",
        "meta_file_train": "metadata_final.csv",
        "meta_file_val": "metadata_final.csv"
    }
]

train_samples, eval_samples = load_tts_samples(
    config.datasets,
    eval_split=True
)

model = Tacotron2(config)

trainer = Trainer(
    TrainerArgs(),
    config,
    output_path="training_output",
    model=model,
    train_samples=train_samples,
    eval_samples=eval_samples
)

trainer.fit()