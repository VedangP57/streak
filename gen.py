#!/usr/bin/env python3
"""Write one small program a day with a local model (Ollama), keep it only if
it compiles and runs, then commit and push it.

Usage: gen.py            # today's program, if not already done
       gen.py --dry-run  # generate and check, but don't write, commit or push
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request

REPO = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(REPO, "daily")
MODEL = "qwen2.5-coder:7b"
OLLAMA = "http://127.0.0.1:11434/api/generate"
TRIES = 4        # write/fix rounds per topic
TOPIC_TRIES = 3  # topics to try before giving up for the day
RUN_TIMEOUT = 60  # seconds, for compile + run

# Generated code runs with no network and can only write inside its temp dir.
SANDBOX = """(version 1)
(allow default)
(deny network*)
(deny file-write*)
(allow file-write* (subpath "{work}") (literal "/dev/null") (literal "/dev/tty")
       (regex #"^/dev/fd/") (regex #"^/dev/ttys"))
"""

LANGS = {
    # name: (extension, fence names, build+run commands in the work dir, prompt note)
    "Python": ("py", ["python", "py"], [["python3", "main.py"]], ""),
    "Go": ("go", ["go"], [["go", "run", "main.go"]], "Use package main."),
    "Rust": ("rs", ["rust", "rs"], [["rustc", "-O", "-o", "prog", "main.rs"], ["./prog"]], ""),
    "Ruby": ("rb", ["ruby", "rb"], [["ruby", "main.rb"]], ""),
    "Swift": ("swift", ["swift"],
              [["swiftc", "-module-cache-path", "mc", "-o", "prog", "main.swift"], ["./prog"]],
              "Write top-level code, no @main."),
    "C": ("c", ["c"], [["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-g", "-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-o", "prog", "main.c"], ["./prog"]], ""),
    "JavaScript": ("js", ["javascript", "js"], [["node", "main.js"]], "Plain Node.js, CommonJS, no packages."),
}

TOPICS = [
    "prints the first 20 Fibonacci numbers",
    "prints all primes below 200 using a sieve",
    "solves the Tower of Hanoi for 4 disks and prints each move",
    "checks a list of words for palindromes and prints the results",
    "converts the numbers 1 to 30 to Roman numerals",
    "prints FizzBuzz from 1 to 50",
    "sorts a fixed list of integers with merge sort and prints before and after",
    "sorts a fixed list of integers with quicksort and prints before and after",
    "runs binary search for several values in a sorted array",
    "counts word frequencies in a hard-coded paragraph and prints the top 5",
    "prints Pascal's triangle with 10 rows",
    "solves the 8 queens puzzle and prints the first solution as a board",
    "computes the greatest common divisor and least common multiple of several pairs",
    "encodes and decodes a message with a Caesar cipher",
    "prints the Collatz sequence for 27 and its length",
    "simulates 10 generations of Conway's Game of Life on a small grid",
    "finds the shortest path in a hard-coded grid maze with breadth-first search",
    "runs Dijkstra's algorithm on a small hard-coded weighted graph",
    "validates a list of credit-card-like numbers with the Luhn algorithm",
    "converts temperatures between Celsius and Fahrenheit in a table",
    "prints a multiplication table from 1 to 9",
    "checks whether strings of brackets are balanced using a stack",
    "computes factorials from 1 to 20",
    "implements a simple queue and demonstrates enqueue and dequeue",
    "implements a binary search tree, inserts values, and prints an in-order traversal",
    "evaluates arithmetic expressions in reverse Polish notation",
    "run-length encodes and decodes a few strings",
    "finds all anagram groups in a hard-coded word list",
    "converts numbers between decimal, binary and hexadecimal",
    "computes the Levenshtein distance between pairs of words",
    "finds the longest common subsequence of two strings",
    "solves the 0/1 knapsack problem for a small hard-coded item list",
    "prints all permutations of the string ABCD",
    "prints all subsets of the set {1, 2, 3, 4}",
    "detects a cycle in a hard-coded directed graph",
    "does a topological sort of a small hard-coded task graph",
    "simulates a bank account with deposits, withdrawals and an overdraft check",
    "computes the mean, median and mode of a hard-coded list",
    "prints a calendar for February 2028",
    "checks which years from 1990 to 2030 are leap years",
    "approximates pi with the Leibniz series and prints the error",
    "approximates the square root of 2 with Newton's method",
    "counts vowels and consonants in a hard-coded sentence",
    "reverses the words in several sentences",
    "implements a tiny stack-based calculator over a fixed program",
    "finds the two numbers in a list that add up to a target",
    "rotates a 4 by 4 matrix by 90 degrees and prints it",
    "multiplies two 3 by 3 matrices and prints the result",
    "prints the prime factorisation of the numbers 2 to 40",
    "finds perfect numbers below 10000",
    "finds Armstrong numbers below 1000",
    "simulates a vending machine as a small state machine",
    "implements an LRU cache with capacity 3 and shows evictions",
    "plays 20 rounds of rock-paper-scissors between two fixed strategies",
    "draws a diamond of asterisks with height 9",
    "compresses a string by counting repeated characters",
    "parses a hard-coded CSV text and prints each column's total",
    "implements a min-heap and uses it to sort numbers",
    "solves a hard-coded Sudoku puzzle with backtracking",
    "converts a hard-coded number of seconds into days, hours, minutes and seconds",
]


def today():
    return datetime.date.today()


def pick(day):
    """Rotate languages daily; walk the topic list so pairs rarely repeat."""
    n = day.toordinal()
    names = list(LANGS)
    return names[n % len(names)], TOPICS[n % len(TOPICS)]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:50]


def already_done(day):
    return os.path.isdir(OUT) and any(f.startswith(day.isoformat()) for f in os.listdir(OUT))


def call(prompt, temperature):
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False,
                       "options": {"temperature": temperature}}).encode()
    req = urllib.request.Request(OLLAMA, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)["response"]


def review(lang, topic, code, output):
    """Second opinion: does the output actually do the task? Returns None if yes,
    else the reason. Catches runs that succeed but print garbage."""
    reply = call(
        f"A {lang} program was asked to: {topic}.\n\nCode:\n```\n{code}\n```\n\n"
        f"Its actual output:\n```\n{output[:3000]}\n```\n\n"
        "Check the output line by line. Is it correct and complete for the task, with no "
        "garbage values, wrong answers or missing parts? Answer with PASS or FAIL on the "
        "first line, then one sentence explaining why.", 0)
    first = reply.strip().splitlines()[0].upper() if reply.strip() else ""
    return None if first.startswith("PASS") else reply.strip()[:600]


def ask_model(lang, topic, note, feedback):
    prompt = (
        f"Write a complete, self-contained {lang} program that {topic}. "
        "Use only the standard library. Take no input and no arguments. "
        "Print the results to standard output and finish in under a second. "
        f"{note} Add a short comment at the top saying what it does. "
        "Reply with exactly one fenced code block and nothing else."
    )
    if feedback:
        prompt += f"\n\nYour previous attempt failed with this error, fix it:\n{feedback[-1500:]}"
    return call(prompt, 0.4)


def extract(reply, fences):
    blocks = re.findall(r"```([\w+#-]*)\n(.*?)```", reply, re.S)
    for tag, code in blocks:
        if tag.lower() in fences:
            return code
    return blocks[0][1] if blocks else None


def check(lang, code):
    """Compile and run in a sandboxed temp dir. Returns (ok, output or error)."""
    ext, _, cmds, _ = LANGS[lang]
    work = os.path.realpath(tempfile.mkdtemp(prefix="streak-"))
    try:
        fname = f"main.{ext}"
        with open(os.path.join(work, fname), "w") as f:
            f.write(code)
        profile = SANDBOX.format(work=work)
        env = dict(os.environ, TMPDIR=work, HOME=work, GOCACHE=os.path.join(work, "gocache"),
                   GOPATH=os.path.join(work, "gopath"), GOFLAGS="-mod=mod", GOTOOLCHAIN="local")
        out = ""
        for cmd in cmds:
            p = subprocess.run(["sandbox-exec", "-p", profile] + cmd, cwd=work, env=env,
                               capture_output=True, text=True, timeout=RUN_TIMEOUT)
            if p.returncode != 0:
                return False, f"$ {' '.join(cmd)}\nexit {p.returncode}\n{p.stdout}\n{p.stderr}"
            out = p.stdout
        if not out.strip():
            return False, "The program printed nothing."
        return True, out
    except subprocess.TimeoutExpired:
        return False, f"Timed out after {RUN_TIMEOUT}s."
    finally:
        shutil.rmtree(work, ignore_errors=True)


def git(*args):
    subprocess.run(["git", *args], cwd=REPO, check=True)


def attempt(lang, topic, fences, note):
    """Up to TRIES rounds of write, run and review. Returns (code, output) or None."""
    feedback = None
    for n in range(1, TRIES + 1):
        code = extract(ask_model(lang, topic, note, feedback), fences)
        if not code:
            feedback = "Your reply had no fenced code block."
            print(f"  try {n}: no code block")
            continue
        ok, result = check(lang, code)
        if ok:
            problem = review(lang, topic, code, result)
            if problem is None:
                return code, result
            result = f"It ran, but the output is wrong:\n{result[:800]}\nReviewer: {problem}"
        feedback = result
        print(f"  try {n}: failed\n" + "\n".join("    " + l for l in result.splitlines()[:6]))
    return None


def main():
    dry = "--dry-run" in sys.argv
    day = today()
    if already_done(day) and not dry:
        print(f"already generated {day}")
        return 0
    lang, first = pick(day)
    ext, fences, _, note = LANGS[lang]
    start = TOPICS.index(first)
    for k in range(TOPIC_TRIES):
        topic = TOPICS[(start + k) % len(TOPICS)]
        print(f"{day}: {lang}, {topic}")
        got = attempt(lang, topic, fences, note)
        if got:
            code, result = got
            break
    else:
        print(f"gave up: {TOPIC_TRIES} topics x {TRIES} tries all failed")
        return 1
    print("  ok, output starts:\n" + "\n".join("    " + l for l in result.splitlines()[:5]))
    if dry:
        return 0
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"{day.isoformat()}-{slug(topic)}.{ext}")
    with open(path, "w") as f:
        f.write(code)
    git("add", path)
    git("commit", "-q", "-m", f"Add {lang}: {topic}")
    git("push", "-q")
    print(f"committed {os.path.relpath(path, REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
