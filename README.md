git init
dvc init

dvc add data/telecomchurn.csv
git add data/telecomchurn.csv.dvc data/.gitignore
git commit -m "Add raw data"

dvc repro

dvc metrics show

dvc repro

dvc exp run --set-param train.n_estimators=200
