# Login Events — Exploratory Data Analysis Report

## Executive Summary

This report analyses 3,000 synthetic login events recorded during October 2026. The purpose was to understand login behaviour, identify data-quality issues, examine security patterns, and compare two CAPTCHA variants.

## Key Findings

**1. Data Quality**
- The dataset contains 3,000 records and 12 columns.
- 30 account-age values were missing.
- No duplicate rows or duplicate event IDs were found.
- No invalid hours or negative values were detected in the checked numerical fields.

**2. Login Behaviour**
- Most login sessions were short: median duration was 67.8 seconds.
- Login activity peaked at 2 PM, with 235 events.
- Desktop accounted for the highest number of events (1,553).

**3. Security Patterns**
- 207 events (6.9%) were flagged.
- Events with more failed login attempts generally showed higher flagged rates.
- Failed attempts and flagged events had a moderate positive Pearson correlation (r = 0.407).

**4. CAPTCHA A/B Test**
- Variant A completion rate: 82.21% (1,248/1,518).
- Variant B completion rate: 86.71% (1,285/1,482).
- Variant B improved completion by 4.49 percentage points.
- The 95% confidence interval was 1.91 to 7.08 percentage points.
- The p-value was 0.000688, indicating a statistically significant difference.

## Recommendations

1. Consider Variant B for further rollout, after confirming fair random assignment.
2. Monitor login events with repeated failed attempts.
3. Review unusual session durations and data-transfer values.
4. Monitor login traffic by hour and device type.
5. Validate these findings using real-world login data.

## Limitations

The dataset is synthetic and may not reflect real user behaviour. Some account-age values are missing, and extreme values may need further investigation. Random assignment for the CAPTCHA experiment could not be independently verified.

## Ten Key Insights

| # | Insight | Evidence (number and sample size) | Chart | So what? |
|---|---|---|---|---|
| 1 | Account age has missing values. | 30 of 3,000 records (1%) have missing account age. | `account_age_distribution.png` | Missing values should be handled before account-age analysis. |
| 2 | Session durations are strongly right-skewed. | Median: 67.8 sec; mean: 114.99 sec; n = 3,000. | `session_duration_distribution.png` | The median better represents a typical session than the mean. |
| 3 | Data transfer is highly right-skewed. | Median: 8,047.5 bytes; mean: 111,058.15 bytes; n = 3,000. | `bytes_sent_distribution.png` | A few very large values raise the average substantially. |
| 4 | Failed login attempts are usually low. | Median: 0; mean: 0.722 attempts; n = 3,000. | `failed_attempts_distribution.png` | Most events have few failed attempts, but higher values need attention. |
| 5 | Desktop is the most common device. | 1,553 of 3,000 events (51.8%). | `login_events_by_device.png` | Desktop activity should be included in routine monitoring. |
| 6 | Pakistan has the highest event count. | 1,151 of 3,000 events (38.4%). | `login_events_by_country.png` | Country-level activity can help prioritise monitoring. |
| 7 | Login activity peaks at 2 PM. | 235 events at 14:00; 3,000 events overall. | `login_activity_by_hour.png` | Monitoring resources can account for busier hours. |
| 8 | Failed attempts are positively associated with flagged events. | Pearson correlation r = 0.407; n = 3,000. | `pearson_correlation_heatmap.png` | Failed attempts may be a useful signal for further security checks. |
| 9 | Flagged rates increase with failed attempts. | 0 attempts: 2.78% (46/1,656); 1: 7.79% (75/963); 2: 14.23% (39/274). | `failed_attempts_vs_flagged.png` | Repeated failed attempts deserve closer review. |
| 10 | CAPTCHA variant B has a higher completion rate. | A: 82.21% (1,248/1,518); B: 86.71% (1,285/1,482); difference: 4.49 percentage points. | `captcha_ab_test_comparison.png` | B performed better in this dataset, but random assignment needs verification. |

**Insight category coverage:** Data quality (1), distributions (3), relationships and group comparisons (3), A/B testing (1), security and login activity (2).

**Overall Conclusion:** Variant B achieved a higher login completion rate. The dataset also revealed useful login and security patterns, but real-world validation is needed before making final operational decisions.