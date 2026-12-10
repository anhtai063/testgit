from runpy import run_path

result = run_path('supervisor_smoke.pyc')['fixture_result']()
if result != 42:
    raise SystemExit('unexpected fixture result')
