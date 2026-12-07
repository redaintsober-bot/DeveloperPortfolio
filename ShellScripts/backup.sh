#!/bin/bash

# Project Backup Script

set -e

SOURCE="."
BACKUP_DIR="Backups"
LOG_FILE="ShellScripts/backup.log"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
ARCHIVE="$BACKUP_DIR/DeveloperPortfolio_$TIMESTAMP.tar.gz"

mkdir -p "$BACKUP_DIR"

echo "Starting backup: $(date)" | tee -a "$LOG_FILE"

tar --exclude='./.git' \
    --exclude='./Backups' \
    -czf "$ARCHIVE" "$SOURCE"

echo "Backup completed successfully." | tee -a "$LOG_FILE"
echo "Archive: $ARCHIVE" | tee -a "$LOG_FILE"
echo "Size: $(du -h "$ARCHIVE" | cut -f1)" | tee -a "$LOG_FILE"
echo "----------------------------------" | tee -a "$LOG_FILE"

echo
echo "Backup created: $ARCHIVE"
