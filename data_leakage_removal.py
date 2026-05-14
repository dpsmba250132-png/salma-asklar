# ============================================================================
# Data Leakage Removal - Prevent Overfitting in Default Prediction Model
# ============================================================================
# This script identifies and removes columns that cause data leakage,
# ensuring the model learns only from information available at loan origination

# Define all columns to remove and why
leakage_cols = {
    # Post-default payment signals — only populated after borrower misses payments
    'days_past_due_principal': 'post-default',
    'months_in_default': 'post-default',
    'principal_debt': 'post-default',
    'principal_balance': 'post-default',
    'principal_paid_total': 'post-default',
    'interest_paid_total': 'post-default',
    'extra_interest_paid_total': 'post-default',
    'late_fee_paid_total': 'post-default',
    'maintenance_fee_paid_total': 'post-default',
    'repaid_amount_total': 'post-default',
    'next_payment_nr': 'post-default',
    'is_early_repaid_within_14_days': 'post-default',
    # Direct target proxies — literally encode the outcome
    'loan_status': 'target-proxy',
    'loan_status_risk': 'target-proxy',
    # Irrelevant IDs and timestamps
    'loan_id': 'irrelevant-id',
    'early_repaid_at': 'irrelevant-timestamp',
    'loan_last_recorded_action_date_local': 'irrelevant-timestamp',
    'next_payment_date_local': 'irrelevant-timestamp',
    'debt_occured_date_local': 'irrelevant-timestamp',
    # Post-origination behaviour
    'months_on_book': 'post-origination',
    'projected_npv_return': 'post-origination',
}

# Identify which columns actually exist in the dataframe
cols_to_drop = [c for c in leakage_cols.keys() if c in df.columns]

# Log what we're removing with categorization
print("=" * 80)
print("DATA LEAKAGE REMOVAL - CATEGORIZED ANALYSIS")
print("=" * 80)
print(f"\nDropping {len(cols_to_drop)} leakage / irrelevant columns:\n")

# Group by category for better readability
categories = {}
for col in cols_to_drop:
    category = leakage_cols[col]
    if category not in categories:
        categories[category] = []
    categories[category].append(col)

for category in sorted(categories.keys()):
    print(f"\n{category.upper()}:")
    for col in sorted(categories[category]):
        print(f"  ✓ {col}")

# Drop the columns
df.drop(columns=cols_to_drop, inplace=True)

# Summary statistics
print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print(f"✓ Dropped:     {len(cols_to_drop)} columns")
print(f"✓ Remaining:   {df.shape[1]} columns, {df.shape[0]:,} rows")
print(f"✓ Memory:      {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
print("\nRemaining columns:")
print(f"{sorted(df.columns.tolist())}")
print("=" * 80)
