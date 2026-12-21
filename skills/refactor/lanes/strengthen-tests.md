# Strengthen behavior tests

Inputs: baseline behavior evidence, uncovered cases, allowed test and fixture paths, and focused and caller commands. Edit tests and fixtures only. Keep production code unchanged.

Exercise the public boundary with deterministic inputs. Add or strengthen assertions for the missing observable outcomes. Keep tests independent of helper names and internal call sequences. Follow `test-name` and `naming`: name the condition and expected outcome, not the mechanism.

For example, replace `works` with `retrying checkout with the same key returns the original receipt without a second charge`. Submit twice, compare the receipt identities and verify one charge in the customer's payment history. Checking only the second response would miss double billing.

Run the affected tests and caller tests against the original production code. Report test paths, names, asserted outcomes, exact commands, exits and failures or skips. If observed behavior conflicts with the established contract, stop and report the conflict. Do not weaken expectations or fix production code here. A fresh test reviewer must decide readiness.
