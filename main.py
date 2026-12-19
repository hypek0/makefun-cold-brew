import os

LINE = "Coffee cubes, not ice: 80g coarse coffee + 640g cold water (1:8), stir 10s, steep 12h, filter twice, never squeeze. Freeze half; dilute 1:1 over cubes. Pinch salt cuts bitterness."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
