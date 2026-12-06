# src/get_data.py - download the Kaggle Titanic data into the project's data/ folder
import shutil
from pathlib import Path
 
# kagglehub: Kaggle's Python client; it reads your token from ~/.kaggle/access_token
import kagglehub
 
# The project folder is one level above src/
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
 
# Download the competition files (kept in a cache, so the second run is instant)
download_path = Path(kagglehub.competition_download("titanic"))
print("Downloaded to:", download_path)
 
# Copy train.csv into the project's data folder
DATA_DIR.mkdir(exist_ok=True)
shutil.copy(download_path / "train.csv", DATA_DIR / "train.csv")
print("Saved:", DATA_DIR / "train.csv")
