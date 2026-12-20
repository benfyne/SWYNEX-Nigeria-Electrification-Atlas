import pandas as pd

# Load the original dataset
df = pd.read_csv("data/raw/nea-mv-distribution-lines-rivers.csv")

# Select records where substation is PH
ph_records = df[df["substation"] == "PH"]

print("\nPH SUBSTATION RECORDS")
print("=" * 60)

print("Number of records:", len(ph_records))

print(
	ph_records[
		[
			"FID",
			"pline_name",
			"pline_type",
			"pline_cond",
			"pole_type",
			"pole_condi",
			"substation",
		]
	].to_string(index=False)
)

print("\n" + "=" * 60)
print("INVESTIGATION COMPLETED")
