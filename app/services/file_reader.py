import io
import pandas as pd
import asyncio


async def read_input_file(contents: bytes, category: str, extension: str):
    try:
        if extension in ['XLSX', 'XLS']:
        
            df = await asyncio.to_thread(pd.read_excel, io.BytesIO(contents))
        elif extension == 'CSV':
            print("csv reader")
            df = await asyncio.to_thread(pd.read_csv, io.StringIO(contents.decode('utf-8')))
        else:
            raise ValueError("Upload a Valid File")
    except Exception as e:
        raise ValueError(f"Failed to read file: {e}")

    
    return df
