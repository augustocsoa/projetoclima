import os
import sys
import platform
import tensorflow as tf
import keras
print(f"Python version: {platform.python_version()}")
print(f"tensorflow version: {tf.__version__}")
print(f"tensorflow is built with cuda: {tf.test.is_built_with_cuda()}")
print(f"keras version: {keras.__version__}")

sys_details = tf.sysconfig.get_build_info()
cuda_version = sys_details["cuda_version"]
cudnn_version = sys_details["cudnn_version"]
print(f"tensorflow build info cuda toolkit version: {cuda_version}")
print(f"tensorflow build info cudnn version: {cudnn_version}")

cuda_toolkit_sys = os.popen("nvcc --version | grep \"release\" | cut -f2 -d, | cut -f3 -d\" \"").read()
print(f"cuda toolkit instaled in system: {cuda_toolkit_sys}")

print(f"tensorflow physical devices: {tf.config.list_physical_devices('GPU')}")

exit(0)
