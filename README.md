# cron-guard

Lightweight, zero-dependency Python CLI wrapper for running scheduled jobs with timeouts, exponential backoff retries, and structured JSON execution logs.

## Why cron-guard?

Standard `cron` entries and systemd timers fail silently or leave dangling processes when a script hangs or hits a transient network error. `cron-guard` wraps any shell command to enforce strict timeouts, retry transient failures, and emit machine-readable logs for self-hosted monitoring pipelines.

## Installation

Requires Python 3.10+.

```bash
git clone [https://github.com/YOUR_USERNAME/cron-guard.git](https://github.com/YOUR_USERNAME/cron-guard.git)
cd cron-guard
