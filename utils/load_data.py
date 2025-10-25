import json
from pathlib import Path

class LoadData:

    def data_loader(filename):
        base_path = Path(__file__).parent.parent.resolve() / "data"
        file_path = base_path / filename

        if not file_path.exists():
            raise FileNotFoundError(f"File not found for {file_path}")
        
        if filename.endswith(".json"):
            with open(file_path) as f:
                return json.load(f)