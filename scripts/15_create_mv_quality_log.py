
import pandas as pd

# ==========================================
# 1. CREATE THE DATA-QUALITY ISSUES LOG
# ==========================================

quality_log = pd.DataFrame({

    "Issue": [
        "Missing line conditions",
        "Missing pole conditions",
        "Missing classifications",
        "Repeated geometries",
        "Classification review flags",
        "Missing substation values",
        "Unusual substation description",
        "Missing operator values",
        "Missing voltage values",
        "Missing voltage_kv values"
    ],

    "Records Affected": [
        27,
        44,
        11,
        15,
        23,
        2591,
        1,
        2718,
        2718,
        2716
    ],

    "Investigation Finding": [
        "Some distribution lines have no recorded condition.",
        "Some poles have no recorded condition.",
        "Some records have incomplete line classifications.",
        "Some geometries occur in multiple records, but the records are not exact duplicates.",
        "Some line names and line types differ from a tentative expected mapping.",
        "Most records have no recorded substation name.",
        "One substation entry contains a transmission-line description instead of a clear substation name.",
        "The operator column is completely empty.",
        "The voltage column is completely empty.",
        "Only two records contain a voltage_kv value."
    ],

    "Decision": [
        "Retain missing values pending verification.",
        "Retain missing values pending verification.",
        "Retain incomplete classifications pending verification.",
        "Retain records; repeated geometry does not prove duplication.",
        "Flag for manual review; do not assume the mapping is authoritative.",
        "Retain missing values; do not invent substation names.",
        "Flag for manual review; retain original text.",
        "Retain the column and document its missing values.",
        "Retain the column and document its missing values.",
        "Retain available values and document missing values."
    ],

    "Status": [
        "Reviewed",
        "Reviewed",
        "Reviewed",
        "Reviewed",
        "Reviewed - pending verification",
        "Reviewed",
        "Reviewed - pending verification",
        "Reviewed",
        "Reviewed",
        "Reviewed"
    ]

})


# ==========================================
# 2. DISPLAY THE QUALITY LOG
# ==========================================

print("\nMV DISTRIBUTION LINES")
print("DATA-QUALITY ISSUES AND DECISIONS LOG")
print("=" * 70)

print(quality_log.to_string(index=False))


# ==========================================
# 3. SAVE THE QUALITY LOG
# ==========================================

quality_log.to_csv(
    "data/cleaned/mv_quality_issues_log.csv",
    index=False
)

print("\n" + "=" * 70)
print("QUALITY LOG SAVED SUCCESSFULLY")
print("Location: data/cleaned/mv_quality_issues_log.csv")
