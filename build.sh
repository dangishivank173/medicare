#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt

# Run database setup/migration
python reset_db.py
