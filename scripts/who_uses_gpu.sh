# who_uses_gpu.sh - processes holding graphics memory (NVIDIA)
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
