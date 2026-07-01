from pathlib import Path
from datetime import datetime

import pandas as pd


def save_report(results):

    Path("reports").mkdir(exist_ok=True)

    df = pd.DataFrame(results)

    filename = datetime.now().strftime("%Y-%m-%d_%H-%M")

    path = f"reports/{filename}.csv"

    df.to_csv(path, index=False)

    print(f"\nResearch report saved:\n{path}")

    return path