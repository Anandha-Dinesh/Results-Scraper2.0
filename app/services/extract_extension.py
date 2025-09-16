import os


def extract_extension(filename):
    _, ext = os.path.splitext(filename)
    ext = ext.lower()
    if ext == '.csv':
        return 'CSV'
    elif ext == '.xlsx' or ext == '.xls':
        return 'XLSX'
    else:
        return 'Unknown'
