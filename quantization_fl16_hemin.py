import onnx
from onnxconverter_common.float16 import convert_float_to_float16

# Paths
input_model_path = "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756.onnx"
output_model_path = "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756_fp16.onnx"

# Load the FP32 ONNX model
model = onnx.load(input_model_path)

# Convert to FP16
model_fp16 = convert_float_to_float16(model)

# Save the FP16 model
onnx.save(model_fp16, output_model_path)

print(f"FP16 model saved to {output_model_path}")
