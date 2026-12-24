import subprocess

result = subprocess.run(
    ["identify", "-format", "%wx%h %x", "out.png"],
    capture_output=True, text=True, check=True,
)
print(result.stdout)   # e.g. 4500x5400 300
