#!/bin/bash
echo "Installing SOHEL GOD MODE 2025..."
sudo apt update -y
sudo apt install python3-pip python3-venv chromium-browser tor -y
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip selenium webdriver-manager
echo "Done! Now run: ./run.sh"
