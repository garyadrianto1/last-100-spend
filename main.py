import os

ENTRY_TEXT = "$58 for the vet to pull my dog's bad tooth, and $42 for his medicine, because he still sleeps by the door like nothing is wrong."


def pick_output_dir():
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return from_env
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def main():
    target_path = os.path.join(pick_output_dir(), "entry.txt")
    _chosen_dir = os.path.dirname(target_path) or "."
    try:
        os.makedirs(_chosen_dir, exist_ok=True)
    except OSError:
        pass
    if not os.path.isdir(_chosen_dir) or not os.access(_chosen_dir, os.W_OK):
        target_path = os.path.join(os.getcwd(), "entry.txt")
    try:
        with open(target_path, "a", encoding="utf-8"):
            pass
    except OSError:
        target_path = os.path.join(os.getcwd(), "entry.txt")
    with open(target_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
