# gpu_info.sh - driver version, memory and temperature (NVIDIA)
nvidia-smi --query-gpu=name,driver_version,memory.total,memory.used,temperature.gpu --format=csv
