# Three pillow-only grievances stack up fast.
# The cool-side flip turns abuse into accusation.
# "Withholding it out of spite" is the twist.
import os

LINE = "Years of your drool, 3am fluff-punches, and floor exile, and you still flip me for the cool side like I've been withholding it out of spite."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
