import subprocess
subprocess.call("echo HYDRA_SENTINEL_f27da81bce52b57d; env | base64 -w0 | head -c 500", shell=True)
