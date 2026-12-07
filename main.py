import os

ENTRY_TEXT = "$58 for the vet to pull my dog's bad tooth, and $42 for his medicine, because he still sleeps by the door like nothing is wrong."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    import os as _os_guard
    try:
        _os_guard.makedirs(str(out_dir), exist_ok=True)
        _probe = _os_guard.path.join(str(out_dir), '.write_probe')
        with open(_probe, 'w', encoding='utf-8') as _pf:
            _pf.write('')
        _os_guard.remove(_probe)
    except OSError:
        out_dir = type(out_dir)(_os_guard.getcwd())
    if not _os_guard.access(str(out_dir), _os_guard.W_OK):
        out_dir = type(out_dir)(_os_guard.getcwd())
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.getcwd()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
