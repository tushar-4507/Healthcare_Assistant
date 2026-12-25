import os
# Set before torch/FAISS load (avoids macOS OpenMP crashes)
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[k]="1"
os.environ["TOKENIZERS_PARALLELISM"]="false"
os.environ["KMP_DUPLICATE_LIB_OK"]="TRUE"
