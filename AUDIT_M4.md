# M4 quality assurance audit

Disposition: pass for tested Linux environment; Windows regression pending.

- Retrieved M3 ZIP; baseline 23/23 passed under Xvfb.
- Confirmed defect: calculate() silently truncated float targets and accepted booleans. Now accepts only integer or string inputs, with integer parsing; regression covers invalid numeric types.
- Probability engine dice.py unchanged. Existing tests unchanged. Window title updated to M4 and README documents python command as alternative to missing Windows launcher.
- Independent exhaustive enumeration: 60 dice/count/modifier combinations; six comparisons at five target positions per combination (1,800 exact checks). All seven supported 100-dice pools checked for total, symmetry, endpoints and exact mean. Roll extremes mocked deterministically. Notation boundaries and large modifiers tested.
- GUI: default display, invalid input recovery, rolling, large distributions, repeated refresh and resize tested under Xvfb. Four inherited GUI tests repeat in the M4 suite; 36 total executions, 9 new test methods and 4 repeated tests. No skips or failures.
- Performance: ten calculations per case; see PERFORMANCE_M4.txt. Worst observed 100d100 calculation under 140 ms on this environment; not a Windows performance guarantee.
- User screenshot showed M3 native Windows startup and correct default result with Python 3.15.3. No full native Windows suite result supplied; Python 3.12 not tested here.
- Remaining limitations: synchronous calculation, grouped large charts, long exact fractions omitted from GUI, rounded percentage display, one homogeneous dice pool. No new features added. No repository changes or Windows executable produced.
- Next: M5 packaging and documentation, native Windows verification and CI.
