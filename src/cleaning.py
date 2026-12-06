def clean_data(df):

    clean = df.copy()

    cleaning_log = []

    duplicates_before = (
        clean.duplicated()
        .sum()
    )

    clean = clean.drop_duplicates()

    cleaning_log.append(
        f"Removed {duplicates_before} duplicate rows"
    )

    clean["Year"] = (
        clean["Year"]
        .astype(int)
    )

    clean["Maternal mortality ratio"] = (
        clean["Maternal mortality ratio"]
        .astype(float)
    )

    cleaning_log.append(
        "Standardized numeric columns"
    )

    return clean, cleaning_log

    return clean, log
