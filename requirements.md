# Requirements and verification

The source was the November 2026 updated review-draft SRD. The following is a condensed traceability record for the portfolio implementation, not a signed stakeholder acceptance document.

| ID | Behavior | Verification in this prototype |
|---|---|---|
| FR-01 | Accept income | test_income_retained, test_initial_form |
| FR-02 | Accept eight required categories | test_all_categories, test_category_shape, test_initial_form |
| FR-03 | Allow zero in every expense | test_zero_every_category |
| FR-04 | Sum eight allocations | test_total, test_zero_expenses |
| FR-05 | Income minus total | test_remaining, test_decimal_precision, test_exact_balance |
| FR-06 | Choose a result | test_result_choice_and_labels, test_expenses_selection, test_sample |
| FR-07 | Descriptive output | test_result_choice_and_labels |
| FR-08 | Reject invalid or negative entries and explain | test_reject_invalid_income, test_reject_invalid_expenses, test_invalid_and_correction |
| FR-09 | Show a negative remaining balance when over budget | test_negative_remaining, test_over_budget |
| FR-10 | Count savings once | test_savings_once |
| NFR-01/02 | Understandable, identified inputs and outputs | test_initial_form checks labels/controls indirectly; manual usability evaluation remains |
| NFR-03 | Use approved implementation language | Python source provided; course approval record not independently verified |
| NFR-04 | Block calculation until invalid inputs corrected | test_invalid_and_correction; implemented as a prototype choice, original requirement was proposed and unapproved |

The original 20 test descriptions were written specifications, not executable tests. The new suite independently implements overlapping checks plus tests for exact decimal arithmetic, category completeness and web input escaping. There is no claim of one-to-one execution of the original specifications or final course certification.

## Prototype design decisions

- Python standard library, HTML and CSS; local browser interface.
- Fixed eight categories with user-entered amounts; zero is valid.
- Reject negative, missing, non-numeric, nonfinite and over-precision entries; at most nine whole-dollar digits and two fractional digits. No silent rounding beyond the accepted input precision.
- When validation fails, retain entries and display relevant field errors; do not calculate until corrected.
- Repeat result choice without re-entering data; clear resets all fields.
- Negative balance is preserved and marked over budget. Zero is distinguished from a negative balance.
- No personal information, account sync, or persistent storage. Local demo only.

Manual checks still recommended: keyboard navigation, screen-reader experience, responsive rendering across browsers, and clarity with a nontechnical user.
