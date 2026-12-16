#!/usr/bin/env python3
"""
MH-Text Classifier Audit — prototype (Route 1 demo)
Input CSV columns: source,silver_label,prediction[,gold_label][,explanation_agreement]
Computes: per-source accuracy, overall accuracy vs silver and vs gold (if present),
silver-vs-gold gap, and whether explanation agreement separates correct from wrong
predictions (it did NOT in TME-MH — that check is the product).
No model inference. No restricted data. Works on the client's own predictions.
Framing: text-classification evaluation only — not diagnosis or screening.
"""
import csv, sys, collections, statistics

def main(path):
    rows = list(csv.DictReader(open(path, newline='', encoding='utf-8')))
    if not rows:
        print("No rows."); return
    by_source = collections.defaultdict(lambda: [0,0])
    silver_ok = gold_ok = n_gold = 0
    agree_correct, agree_wrong = [], []
    for r in rows:
        pred = r['prediction'].strip()
        by_source[r['source']][1] += 1
        if pred == r['silver_label'].strip():
            silver_ok += 1; by_source[r['source']][0] += 1
        if r.get('gold_label','').strip():
            n_gold += 1
            correct = pred == r['gold_label'].strip()
            gold_ok += correct
            if r.get('explanation_agreement','').strip():
                (agree_correct if correct else agree_wrong).append(float(r['explanation_agreement']))
    n = len(rows)
    print(f"Rows audited: {n}")
    print(f"Accuracy vs SILVER labels: {silver_ok/n:.3f}")
    if n_gold:
        print(f"Accuracy vs GOLD labels:   {gold_ok/n_gold:.3f}  (n={n_gold})")
        print(f"Silver-vs-gold gap:        {silver_ok/n - gold_ok/n_gold:+.3f}")
    print("\nPer-source accuracy (vs silver):")
    for s,(ok,tot) in sorted(by_source.items()):
        print(f"  {s:20s} {ok/tot:.3f}  (n={tot})")
    if agree_correct and agree_wrong:
        print(f"\nExplanation agreement — correct preds: {statistics.mean(agree_correct):.3f} | wrong preds: {statistics.mean(agree_wrong):.3f}")
        print("If these are close, explanations do NOT signal correctness — the TME-MH finding.")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv)>1 else "sample_synthetic.csv")
