import pandas as pd
from typing import Dict, Generator

class ParquetReader:

    def __init__(self, file_path: str, batch_size: int = 10000):
        self.file_path = file_path
        self.batch_size = batch_size

    def stream_records(self) -> Generator[Dict, None, None]:
        for chunk in pd.read_parquet(self.file_path, chunksize=self.batch_size):
            for record in chunk.to_dict(orient="records"):
                yield record



class TestParquetReader:

    def test_stream_records(self):
        reader = ParquetReader("tests/data/sample.parquet", batch_size=2)
        records = list(reader.stream_records())

        assert len(records) == 4  # Assuming the sample.parquet has 4 records
        assert records[0]["id"] == 1
        assert records[1]["id"] == 2
        assert records[2]["id"] == 3
        assert records[3]["id"] == 4
