import pandas as pd
from src.pipeline import normalize_text
from src.evaluate import evaluate

def main():
    # Load test data
    test_df = pd.read_csv('data/test.csv')
    test_data = test_df.to_dict('records')
    
    print("Sample Normalizations:")
    # Run on first 5 samples
    for i in range(min(5, len(test_data))):
        raw = test_data[i]['raw_text']
        pred = normalize_text(raw)
        gt = test_data[i]['normalized_text']
        print(f"Raw: {raw}")
        print(f"Predicted: {pred}")
        print(f"Ground Truth: {gt}")
        print("-" * 50)
    
    # Evaluate on full test set
    evaluate(normalize_text, test_data)

if __name__ == '__main__':
    main()