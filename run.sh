set -eu
python3 -B symbolic.py
python3 -B verify.py bounds.json
python3 -B controls.py
python3 -B independent.py
