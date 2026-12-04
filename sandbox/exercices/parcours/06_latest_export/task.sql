SELECT delivery_id, exported_at, cost_chf
FROM staging.typed WHERE delivery_id IN ('L002', 'L011');
