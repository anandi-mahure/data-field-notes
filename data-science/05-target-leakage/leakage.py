"""Lesson 05: a fraud model that looks perfect because it cheats."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

# When does each column become known? The model scores a claim the day it is filed.
KNOWN_AT = {
    "claim_amount": "filed",
    "days_since_policy_start": "filed",
    "prior_claims": "filed",
    "investigator_assigned": "after_review",  # set by the fraud team, after the fact
}


def make_claims(n=2000, seed=42):
    """Synthetic claims. Fraud is mildly linked to the filed-time columns."""
    rng = np.random.default_rng(seed)
    days = rng.integers(1, 1500, n)
    prior = rng.poisson(0.6, n)
    amount = rng.gamma(2.0, 1500.0, n)
    score = -3.0 + 0.9 * (days < 60) + 0.5 * prior + amount / 8000
    is_fraud = rng.random(n) < 1 / (1 + np.exp(-score))
    # Investigators are sent to almost every fraud case and a few others.
    investigator = np.where(is_fraud, rng.random(n) < 0.97, rng.random(n) < 0.03)
    return pd.DataFrame({
        "claim_amount": amount.round(2),
        "days_since_policy_start": days,
        "prior_claims": prior,
        "investigator_assigned": investigator.astype(int),
        "is_fraud": is_fraud.astype(int),
    })


def usable_features(known_at, stage="filed"):
    """Keep only columns that exist at the moment the model makes its prediction."""
    return [col for col, when in known_at.items() if when == stage]


def holdout_auc(df, features, seed=42):
    """Train on 70%, report ROC AUC on the held-out 30%."""
    X_train, X_test, y_train, y_test = train_test_split(
        df[features], df["is_fraud"], test_size=0.3, random_state=seed,
        stratify=df["is_fraud"])
    model = LogisticRegression(max_iter=1000).fit(X_train, y_train)
    return roc_auc_score(y_test, model.predict_proba(X_test)[:, 1])


if __name__ == "__main__":
    claims = make_claims()
    print(f"claims: {len(claims)}, fraud rate: {claims['is_fraud'].mean():.1%}")
    print(f"AUC with every column:     {holdout_auc(claims, list(KNOWN_AT)):.3f}")
    print(f"AUC with filed-time only:  {holdout_auc(claims, usable_features(KNOWN_AT)):.3f}")
