# Offline demo

Run from the repository root:

```bash
python demos/demo.py
```

This standalone example uses deterministic fictional prices, calculates moving averages and illustrates reward/risk arithmetic. It does not invoke the production agent, make network calls, send messages, use private holdings or assert predictive performance.

For the existing production dashboard, install requirements and run:

```bash
python -m streamlit run dashboard/streamlit_app.py
```

Live data may require network access. Never enter private holdings in a publicly hosted demo.
