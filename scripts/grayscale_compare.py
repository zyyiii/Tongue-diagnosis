from pathlib import Path
from time import perf_counter
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
image_path = sorted(RAW_DIR.rglob("*.jpg"))[0]

with Image.open(image_path) as img:
    rgb = np.array(img.convert("RGB"))
print("测试图片：", image_path.relative_to(ROOT))
print("rgb.shape =", rgb.shape)
print("rgb.dtype =", rgb.dtype)

def gray_loop(rgb_array):
    height, width, _ = rgb_array.shape
    gray = np.zeros((height, width), dtype=np.uint8)

    for y in range(height):
        for x in range(width):
            r, g, b = rgb_array[y, x]
            value = 0.299 * r + 0.587 * g + 0.114 * b
            gray[y, x] = int(value)

    return gray

def gray_numpy(rgb_array):
    r = rgb_array[:, :, 0]
    g = rgb_array[:, :, 1]
    b = rgb_array[:, :, 2]

    gray_float = 0.299 * r + 0.587 * g + 0.114 * b
    return gray_float.astype(np.uint8)

loop_result = gray_loop(rgb)
numpy_result = gray_numpy(rgb)

print("\n两种方法结果是否完全一致：", np.array_equal(loop_result, numpy_result))
difference = np.abs(loop_result.astype(np.int16) - numpy_result.astype(np.int16))
print("最大绝对差异：", difference.max())

RUNS = 5
loop_times = []
for _ in range(RUNS):
    start = perf_counter()
    gray_loop(rgb)
    loop_times.append(perf_counter() - start)

numpy_times = []
for _ in range(RUNS):
    start = perf_counter()
    gray_numpy(rgb)
    numpy_times.append(perf_counter() - start)

loop_avg = sum(loop_times) / RUNS
numpy_avg = sum(numpy_times) / RUNS
speedup = loop_avg / numpy_avg

print("\n纯 for 循环 5 次耗时（秒）：", [round(t, 4) for t in loop_times])
print("NumPy 5 次耗时（秒）：", [round(t, 6) for t in numpy_times])
print(f"纯 for 循环平均耗时：{loop_avg:.4f} 秒")
print(f"NumPy 向量化平均耗时：{numpy_avg:.6f} 秒")
print(f"加速倍数（纯 for ÷ NumPy）：{speedup:.1f} 倍")