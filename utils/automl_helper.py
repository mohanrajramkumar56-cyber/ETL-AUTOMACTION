import pandas as pd

def suggest_transformations(df: pd.DataFrame):
    suggestions = []
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            suggestions.append(f"✔ Consider normalizing or scaling '{col}'.")
        if pd.api.types.is_string_dtype(df[col]):
            suggestions.append(f"✔ Check for missing values or inconsistent formatting in '{col}'.")
    return suggestions if suggestions else ["No transformations suggested."]
