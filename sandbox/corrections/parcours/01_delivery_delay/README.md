```python
deliveries["gap_min"] = deliveries["actual"] - deliveries["promised"]
deliveries["delay_min"] = deliveries["gap_min"].clip(lower=0)
```

Les écarts de L001 à L003 valent −5, +10 et 0. Le total des écarts vaut **5** et le total des retards **10**. Les deux valeurs de L004 restent inconnues.
