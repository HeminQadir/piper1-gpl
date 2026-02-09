# Note: Before running this file run  conda activate onnx-quant

import onnx
import numpy as np
from onnxruntime.quantization import quantize_dynamic, QuantType
from onnx import numpy_helper

# --- Paths ---
input_model_path = "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756.onnx"
output_model_path = "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756_int8.onnx"

# --- Step 1: Optional weight pruning for very small values ---
model = onnx.load(input_model_path)

for tensor in model.graph.initializer:
    arr = numpy_helper.to_array(tensor).copy()  # <-- make a writable copy
    arr[np.abs(arr) < 1e-3] = 0                # zero-out tiny weights
    tensor.CopyFrom(numpy_helper.from_array(arr, tensor.name))

onnx.save(model, "tmp_pruned.onnx")
print("Step 1: Tiny weights pruned.")

# --- Step 2: Dynamic INT8 quantization for MatMul only ---
quantize_dynamic(
    model_input="tmp_pruned.onnx",
    model_output=output_model_path,
    weight_type=QuantType.QInt8,
    op_types_to_quantize=["MatMul"]
)
print(f"Step 2: MatMul weights quantized. Optimized model saved to {output_model_path}")


exit()


from onnxruntime.quantization import quantize_dynamic, QuantType

# Only quantize MatMul ops, leave Conv ops as FP32
quantize_dynamic(
    model_input="/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756.onnx",
    model_output="/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756_int8.onnx",
    weight_type=QuantType.QInt8,
    op_types_to_quantize=["MatMul"]
)


exit()


from onnxruntime.quantization import quantize_dynamic, QuantType

def quantize_onnx_model(
    input_model: str,
    output_model: str
) -> None:
    quantize_dynamic(
        model_input=input_model,
        model_output=output_model,
        weight_type=QuantType.QInt8
    )
    print(f"Quantized model saved to: {output_model}")


if __name__ == "__main__":
    input_model_path = "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756.onnx"
    output_model_path = "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756_int8.onnx"

    quantize_onnx_model(input_model_path, output_model_path)
