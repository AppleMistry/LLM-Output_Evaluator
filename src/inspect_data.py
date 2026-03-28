from pathlib import Path
import pandas as pd

project_root = Path(__file__).resolve().parent.parent

prompts_path = project_root / "data" / "prompts.csv"
outputs_path = project_root / "data" / "outputs.csv"
evaluations_path = project_root / "data" / "evaluations.csv"

prompts = pd.read_csv(prompts_path)
outputs = pd.read_csv(outputs_path)
evaluations = pd.read_csv(evaluations_path)

print("=== PROMPTS ===")
print(prompts.head(), "\n")

print("=== OUTPUTS ===")
print(outputs.head(), "\n")

print("=== EVALUATIONS ===")
print(evaluations.head(), "\n")

print("Prompt count:", len(prompts))
print("Output count:", len(outputs))
print("Evaluation count:", len(evaluations))