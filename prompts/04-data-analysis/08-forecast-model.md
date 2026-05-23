## Predictive Forecast Model Builder

**Purpose**: Build and evaluate forecasting models for business planning.

**Prompt**:
```
Build a forecast model for {{forecast_target}} using historical data.

Historical data: {{historical_data}}
Time periods: {{time_periods}}
Seasonality: {{seasonality_pattern}} (daily, weekly, monthly, quarterly, yearly)
External factors: {{external_factors}} (holidays, promotions, market trends)

Model specifications:

1. Data Preparation
   - Outlier treatment
   - Missing value imputation
   - Trend decomposition (trend, seasonal, residual)
   - Feature engineering (lags, rolling windows, date features)

2. Model Selection
   - Candidate models: {{candidate_models}} (ARIMA, Prophet, LSTM, XGBoost, ensemble)
   - Evaluation metric: {{evaluation_metric}} (MAPE, RMSE, MAE, sMAPE)
   - Cross-validation strategy
   - Model comparison results

3. Forecast Output
   - Point forecast for next {{forecast_horizon}} periods
   - Prediction intervals (80%, 95% confidence)
   - Scenario analysis (optimistic, base, pessimistic)
   - Key drivers and their contributions

4. Model Limitations
   - Known assumptions
   - Data quality issues
   - Regime change risks
   - Model drift monitoring plan

5. Business Integration
   - How to use forecast in decision-making
   - Update cadence
   - Alert thresholds for significant deviations
   - Stakeholder communication template

Output as a complete forecast package with methodology documentation.
```
