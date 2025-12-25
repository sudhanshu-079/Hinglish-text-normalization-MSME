import json
import pandas as pd
import os

def load_json_to_csv(json_path, csv_path):
    """
    Load JSON file and convert to CSV with raw_text and normalized_text columns.
    Automatically detects the keys for raw and normalized text.
    """
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    if not data:
        raise ValueError(f"No data in {json_path}")
    
    sample = data[0]
    raw_key = None
    norm_key = None
    
    for key in sample.keys():
        if ('input' in key.lower() or 'text' in key.lower()) and 'normalized' not in key.lower():
            raw_key = key
        if 'normalized' in key.lower():
            norm_key = key
    
    if not raw_key or not norm_key:
        raise ValueError(f"Could not detect keys in {json_path}. Sample: {sample}")
    
    df = pd.DataFrame({
        'raw_text': [item[raw_key] for item in data],
        'normalized_text': [item[norm_key] for item in data]
    })
    
    df.to_csv(csv_path, index=False, encoding='utf-8')
    print(f"Converted {json_path} to {csv_path}")

if __name__ == '__main__':
    # Assuming the script is run from hinglish_text_normalization/
    json_dir = '../dataset/'
    mappings = {
        'hinglishNorm_trainSet.json': 'data/train.csv',
        'hinglishNorm_testSet.json': 'data/test.csv',
        'hinglishNorm (1).json': 'data/norm.csv'
    }
    
    for json_file, csv_file in mappings.items():
        json_path = os.path.join(json_dir, json_file)
        if os.path.exists(json_path):
            load_json_to_csv(json_path, csv_file)
        else:
            print(f"Warning: {json_path} not found")