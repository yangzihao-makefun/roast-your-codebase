import os
LINE = "Our codebase has three date libraries, two auth systems, and one function named handleStuff that everyone fears more than the CEO."
def get_line():
    return LINE
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())
if __name__ == "__main__":
    main()
