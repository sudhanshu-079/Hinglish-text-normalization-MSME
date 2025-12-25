import difflib

def evaluate(pipeline_func, test_data):
    """
    Evaluate the pipeline on test data.
    Compute exact match, token-level accuracy, token overlap ratio, and WER.
    """
    exact_matches = 0
    total_tokens = 0
    correct_tokens = 0
    total_overlap = 0
    total_wer = 0
    
    for item in test_data:
        raw = item['raw_text']
        pred = pipeline_func(raw)
        gt = item['normalized_text']
        
        if pred.strip() == gt.strip():
            exact_matches += 1
        
        pred_tokens = pred.split()
        gt_tokens = gt.split()
        
        # Token-level accuracy (position-wise)
        min_len = min(len(pred_tokens), len(gt_tokens))
        total_tokens += len(gt_tokens)
        for i in range(min_len):
            if pred_tokens[i] == gt_tokens[i]:
                correct_tokens += 1
        
        # Token overlap ratio
        pred_set = set(pred_tokens)
        gt_set = set(gt_tokens)
        overlap = len(pred_set & gt_set) / len(pred_set | gt_set) if pred_set | gt_set else 0
        total_overlap += overlap
        
        # Word Error Rate (WER) approximation
        wer = difflib.SequenceMatcher(None, gt_tokens, pred_tokens).ratio()
        total_wer += (1 - wer)
    
    accuracy = exact_matches / len(test_data) if test_data else 0
    token_acc = correct_tokens / total_tokens if total_tokens else 0
    avg_overlap = total_overlap / len(test_data) if test_data else 0
    avg_wer = total_wer / len(test_data) if test_data else 0
    
    print("Evaluation Report:")
    print(f"Exact match accuracy: {accuracy:.4f}")
    print(f"Token-level accuracy: {token_acc:.4f}")
    print(f"Average token overlap ratio: {avg_overlap:.4f}")
    print(f"Average Word Error Rate (WER): {avg_wer:.4f}")