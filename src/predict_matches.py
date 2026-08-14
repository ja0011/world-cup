import numpy as np
import pandas as pd
from scipy.stats import poisson

N_SIMULATIONS = 10000
MAX_GOALS = 8
rng = np.random.default_rng(42)

fixtures = pd.read_csv('data/final/predictions_base.csv')

# League-average goals sets the baseline every team's attack/defense strength
# is measured against (Dixon-Coles style multiplicative model).
strength = pd.read_csv('data/processed/team_strength.csv')
league_avg_goals = strength['avg_goals_for'].mean()

fixtures['home_attack'] = fixtures['home_atk'] / league_avg_goals
fixtures['home_defense'] = fixtures['home_def'] / league_avg_goals
fixtures['away_attack'] = fixtures['away_atk'] / league_avg_goals
fixtures['away_defense'] = fixtures['away_def'] / league_avg_goals

fixtures['home_exp_goals'] = fixtures['home_attack'] * fixtures['away_defense'] * league_avg_goals
fixtures['away_exp_goals'] = fixtures['away_attack'] * fixtures['home_defense'] * league_avg_goals

def predict_match(home_exp, away_exp):
    goals = np.arange(0, MAX_GOALS + 1)
    home_probs = poisson.pmf(goals, home_exp)
    away_probs = poisson.pmf(goals, away_exp)
    score_matrix = np.outer(home_probs, away_probs)

    home_win = np.tril(score_matrix, -1).sum()
    draw = np.trace(score_matrix)
    away_win = np.triu(score_matrix, 1).sum()

    home_goals, away_goals = np.unravel_index(score_matrix.argmax(), score_matrix.shape)

    home_samples = rng.poisson(home_exp, N_SIMULATIONS)
    away_samples = rng.poisson(away_exp, N_SIMULATIONS)
    sim_home_win = (home_samples > away_samples).mean()
    sim_draw = (home_samples == away_samples).mean()
    sim_away_win = (home_samples < away_samples).mean()

    return pd.Series({
        'pred_home_goals': home_goals,
        'pred_away_goals': away_goals,
        'prob_home_win': home_win,
        'prob_draw': draw,
        'prob_away_win': away_win,
        'sim_prob_home_win': sim_home_win,
        'sim_prob_draw': sim_draw,
        'sim_prob_away_win': sim_away_win,
    })

predictions = fixtures.apply(
    lambda row: predict_match(row['home_exp_goals'], row['away_exp_goals']), axis=1
)
fixtures = pd.concat([fixtures, predictions], axis=1)

def pick_outcome(row):
    probs = {'home': row['prob_home_win'], 'draw': row['prob_draw'], 'away': row['prob_away_win']}
    pick = max(probs, key=probs.get)
    if pick == 'home':
        return row['home_team']
    if pick == 'away':
        return row['away_team']
    return 'Draw'

fixtures['predicted_winner'] = fixtures.apply(pick_outcome, axis=1)
fixtures['actual_winner'] = fixtures['winner'].fillna('Draw')

# Evaluate against the real 2026 tournament results (already known — this
# functions as a backtest of the model rather than a live forecast).
correct = (fixtures['predicted_winner'] == fixtures['actual_winner']).sum()
total = len(fixtures)
print(f"Outcome accuracy (win/draw/loss): {correct}/{total} = {correct / total:.1%}")

exact_score = (
    (fixtures['pred_home_goals'] == fixtures['home_score']) &
    (fixtures['pred_away_goals'] == fixtures['away_score'])
).sum()
print(f"Exact scoreline accuracy: {exact_score}/{total} = {exact_score / total:.1%}")

mae_home = (fixtures['pred_home_goals'] - fixtures['home_score']).abs().mean()
mae_away = (fixtures['pred_away_goals'] - fixtures['away_score']).abs().mean()
print(f"Mean absolute error - home goals: {mae_home:.2f}, away goals: {mae_away:.2f}")

by_stage = fixtures.groupby('stage').apply(
    lambda g: (g['predicted_winner'] == g['actual_winner']).mean()
)
print("\nAccuracy by stage:")
print(by_stage)

fixtures.to_csv('data/final/predictions_final.csv', index=False)
print("\nSaved data/final/predictions_final.csv")
