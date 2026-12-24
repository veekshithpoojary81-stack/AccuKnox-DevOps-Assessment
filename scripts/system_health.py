import logging
import os
import sys
from pathlib import Path

import psutil


# Configurable thresholds
CPU_THRESHOLD = float(os.getenv("CPU_THRESHOLD", "80"))
MEMORY_THRESHOLD = float(os.getenv("MEMORY_THRESHOLD", "80"))
DISK_THRESHOLD = float(os.getenv("DISK_THRESHOLD", "85"))
PROCESS_THRESHOLD = int(os.getenv("PROCESS_THRESHOLD", "200"))


# Configure logging
LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "system_health.log"),
        logging.StreamHandler(sys.stdout)
    ]
)


def check_threshold(resource, usage, threshold):
    """Generate an alert when resource usage exceeds its threshold."""

    if usage > threshold:
        logging.warning(
            "ALERT: %s usage is %.1f%% (Threshold: %.1f%%)",
            resource, usage, threshold
        )
    else:
        logging.info("%s usage: %.1f%%", resource, usage)


def check_cpu():
    """Monitor CPU utilization."""

    cpu_usage = psutil.cpu_percent(interval=1)
    check_threshold("CPU", cpu_usage, CPU_THRESHOLD)


def check_memory():
    """Monitor system memory utilization."""

    memory = psutil.virtual_memory()
    check_threshold("Memory", memory.percent, MEMORY_THRESHOLD)


def check_disk():
    """Monitor root filesystem usage."""

    disk = psutil.disk_usage("/")
    check_threshold("Disk", disk.percent, DISK_THRESHOLD)


def check_processes():
    """Display process count and top memory-consuming processes."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            info = process.info

            if info["memory_percent"] is not None:
                processes.append(info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

        process_count = len(psutil.pids())

    logging.info("Total processes detected: %d", process_count)

    if process_count > PROCESS_THRESHOLD:
        logging.warning(
            "ALERT: Process count is %d (Threshold: %d)",
            process_count,
            PROCESS_THRESHOLD
        )

    top_processes = sorted(
        processes,
        key=lambda item: item["memory_percent"],
        reverse=True
    )[:5]

    logging.info("Top 5 memory-consuming processes:")

    for process in top_processes:
        logging.info(
            "PID: %s | Name: %s | Memory: %.2f%%",
            process["pid"],
            process["name"],
            process["memory_percent"]
        )


def main():
    """Run all system health checks."""

    logging.info("=" * 50)
    logging.info("SYSTEM HEALTH MONITOR STARTED")
    logging.info("=" * 50)

    checks = [
        check_cpu,
        check_memory,
        check_disk,
        check_processes
    ]

    errors = 0

    for check in checks:
        try:
            check()
        except Exception as error:
            logging.error("%s failed: %s", check.__name__, error)
            errors += 1

    logging.info("System health check completed")
    logging.info("=" * 50)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())