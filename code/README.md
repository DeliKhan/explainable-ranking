# Interactive Explainable Ranking


https://github.com/user-attachments/assets/8628e324-4f59-4f44-80b2-b9116d38210d

Please watch video first





[**Link to CHI 2026 Paper**](https://doi.org/10.1145/3772318.3790810)


## Setup
First, run the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

## How to Use

1. **Load your data** — Upload the CSV/TSV file. Enable AI. Ensure no criteria is greyed out.
2. **Set your target ranking** — Use the User Insertion Sort to set up your initial ranking.
3. **Adjust criterion weights** — In the Weights panel, drag the weight bars to change how much each criterion matters. Click Estimate Weights to automatically find weights that best explain your ranking.
4. **Identify conflicts** — The Rank Comparison slope chart highlights conflicts between your target ranking and the weight-based ranking. Green lines mean agreement; red lines mean contradiction.
5. **Resolve conflicts** — Adjust weights or adjust your ranking to resolve the inconsistency.
7. **Export** — When satisfied, take a screenshot of the page and send.
