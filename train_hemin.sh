#!/bin/bash

python3 -m piper.train fit \
  --data.voice_name "Azad" \
  --data.csv_path kurdish_text_phonemized.csv \
  --data.audio_dir /mnt/gigant1TB/Linux_Desktop/Aspensys/TTS_V2/ourset/wavs/ \
  --model.sample_rate 16000 \
  --model.mel_fmin 0.0 \
  --model.mel_fmax 4000.0 \
  --data.phoneme_type text \
  --data.espeak_voice "en-us" \
  --data.cache_dir /home/gigant/piper1-gpl/cashe/ \
  --data.config_path /home/gigant/piper1-gpl/English_Model_Low/config.json \
  --data.batch_size 32 \
  --ckpt_path /home/gigant/piper1-gpl/English_Model_Low/epoch_D2307-step_558536.ckpt  \
  --trainer.accelerator gpu \
  --trainer.devices 1 \
#  --data.num_workers 16 \
  
#  --trainer.strategy single_device