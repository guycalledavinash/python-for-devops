# Disk usage reporter

`disk_usage_report.py` recursively scans a directory and lists regular files
that meet a minimum size. It skips symbolic links and handles inaccessible
paths without stopping the scan.

Run it with the default 100 MB threshold:

```bash
python Day-13/disk_usage_report.py .
```

Set a different threshold in megabytes:

```bash
python Day-13/disk_usage_report.py ./logs --min-mb 50
```

