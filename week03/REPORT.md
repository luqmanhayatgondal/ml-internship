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

## Insight Coverage

The notebook contains 10 documented insights covering data quality, distributions, relationships, A/B testing, security, and login activity.

**Overall Conclusion:** Variant B achieved a higher login completion rate. The dataset also revealed useful login and security patterns, but real-world validation is needed before making final operational decisions.

