import re
import subprocess
import matplotlib.pyplot as plt


thread_counts = []
speedups = []

for num_threads in range(2, 17):
    result = subprocess.run(
        # I5 12600kf : all tasks run on the P cores.
        [ 
            # "taskset",
            # "-c",
            # "0-11",
            "./mandelbrot",
            "--threads",
            str(num_threads),
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    # 匹配：
    # (3.42x speedup from 4 threads)
    match = re.search(
        r"([\d.]+)x speedup from (\d+) threads",
        result.stdout,
    )

    if match:
        speedup = float(match.group(1))
        threads = int(match.group(2))

        thread_counts.append(threads)
        speedups.append(speedup)

        print(f"{threads} threads: {speedup:.2f}x")
    else:
        print(f"无法解析 {num_threads} 线程的运行结果")
        print(result.stdout)


# 实际加速比
plt.plot(
    thread_counts,
    speedups,
    marker="o",
    label="Measured speedup",
)

# 理想加速比
plt.plot(
    thread_counts,
    thread_counts,
    linestyle="--",
    label="Ideal speedup",
)

plt.xlabel("Number of threads")
plt.ylabel("Speedup")
plt.title("Mandelbrot Thread Speedup")

plt.xticks(thread_counts)
plt.grid()
plt.legend()
plt.tight_layout()

plt.savefig("speedup.png")
plt.show()