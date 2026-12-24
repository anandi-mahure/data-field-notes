"""Lesson 05 check: the leaky column inflates the score; removing it gives the honest one."""

from leakage import KNOWN_AT, holdout_auc, make_claims, usable_features


def test_only_filed_time_columns_are_usable():
    features = usable_features(KNOWN_AT)
    assert "investigator_assigned" not in features
    assert features == ["claim_amount", "days_since_policy_start", "prior_claims"]


def test_leaky_model_looks_near_perfect():
    claims = make_claims()
    assert holdout_auc(claims, list(KNOWN_AT)) > 0.95


def test_honest_model_is_much_weaker():
    claims = make_claims()
    leaky = holdout_auc(claims, list(KNOWN_AT))
    honest = holdout_auc(claims, usable_features(KNOWN_AT))
    assert 0.55 < honest < 0.80
    assert leaky - honest > 0.2


def test_leaky_column_alone_nearly_predicts_the_label():
    claims = make_claims()
    agreement = (claims["investigator_assigned"] == claims["is_fraud"]).mean()
    assert agreement > 0.95
