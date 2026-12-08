# Verification notes

## Byte-compile the entrypoint

```bash
python3 -m py_compile main.py
```

The command exits quietly when the file compiles cleanly.

## Two runs, one output

```bash
rm -rf /tmp/out-data2-1 /tmp/out-data2-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-data2-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-data2-2 python3 main.py
cmp /tmp/out-data2-1/entry.txt /tmp/out-data2-2/entry.txt
```

`cmp` prints nothing: both runs wrote byte-identical files. That is
expected, because `main.py` only writes one fixed string — it reads
no clock, draws no random numbers and fetches nothing.

## The one-line gate

```bash
python3 -c "t=open('/tmp/out-data2-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-data2-1/entry.txt
```

The entry is a single line of 129 characters (129 bytes), inside the
1–140 character window, with no trailing newline.
