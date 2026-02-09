#!/bin/bash

python3 -m piper.train.export_onnx \
  --checkpoint /home/gigant/piper1-gpl/lightning_logs/version_0/checkpoints/epoch=2756-step=53694.ckpt \
  --output-file ./final_model_epoch_2756.onnx