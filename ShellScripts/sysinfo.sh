#!/bin/bash

# System Information Report
# Displays and saves basic Linux system details.

set -e

mkdir -p ShellScripts

REPORT="ShellScripts/system_info.txt"

{
    echo "================================"
    echo "       SYSTEM INFORMATION"
    echo "================================"
    echo
    echo "Date: $(date)"
    echo "Hostname: $(hostname)"
    echo "Operating System:"
    grep PRETTY_NAME /etc/os-release | cut -d '"' -f 2
    echo
    echo "Kernel:"
    uname -r
    echo
    echo "CPU Information:"
    lscpu | grep -E 'Model name|CPU\(s\):|Core\(s\) per socket|Thread\(s\) per core'
    echo
    echo "Memory:"
    free -h
    echo
    echo "Disk Usage:"
    df -h /
    echo
    echo "================================"
} | tee "$REPORT"

echo
echo "Report saved to $REPORT"
