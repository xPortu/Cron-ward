#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
import time


def run_with_guard(command: list[str], retries: int, timeout: float, backoff: float) -> dict:
    start_time = time.monotonic()
    last_code = 1
    error_reason = None

    for attempt in range(1, retries + 2):
        try:
            result = subprocess.run(
                command,
                timeout=timeout,
                capture_output=True,
                text=True,
            )
            last_code = result.returncode
            if last_code == 0:
                return {
                    "command": " ".join(command),
                    "status": "success",
                    "attempts": attempt,
                    "duration_sec": round(time.monotonic() - start_time, 3),
                    "exit_code": 0,
                }
            error_reason = f"non_zero_exit:{last_code}"
        except subprocess.TimeoutExpired:
            last_code = 124
            error_reason = "timeout_expired"
        except FileNotFoundError:
            last_code = 127
            error_reason = "command_not_found"
            break

        if attempt <= retries:
            time.sleep(backoff * (2 ** (attempt - 1)))

    return {
        "command": " ".join(command),
        "status": "failed",
        "attempts": attempt,
        "duration_sec": round(time.monotonic() - start_time, 3),
        "exit_code": last_code,
        "error": error_reason,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run commands with retries and timeouts.")
    parser.add_argument("--retries", type=int, default=2, help="Number of retries on failure")
    parser.add_argument("--timeout", type=float, default=30.0, help="Timeout per attempt in seconds")
    parser.add_argument("--backoff", type=float, default=1.0, help="Initial backoff delay in seconds")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="Command to execute")
    args = parser.parse_args()

    cmd = [c for c in args.command if c != "--"]
    if not cmd:
        parser.error("You must provide a command to run.")

    report = run_with_guard(cmd, retries=args.retries, timeout=args.timeout, backoff=args.backoff)
    print(json.dumps(report))
    sys.exit(report["exit_code"])


if __name__ == "__main__":
    main()

