import os, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv("data/processed/observations.csv")

os.makedirs("assets/figures", exist_ok=True)

# 图1：游客数 vs 噪声
plt.scatter(df["visitor_count_est"], df["noise_db_est"], alpha=0.6)
plt.xlabel("Estimated Visitor Count"); plt.ylabel("Noise Level (dB(A))")
plt.title("Visitor Density vs Noise Level (Pilot)")
plt.savefig("assets/figures/visitor_noise_correlation.png", dpi=300); plt.close()

# 图2：行为频次
df["panda_behavior_codes"].value_counts().plot(kind="bar")
plt.title("Panda Behavior Frequency (Pilot)")
plt.xlabel("Behavior"); plt.ylabel("Count")
plt.savefig("assets/figures/panda_behavior_frequency.png", dpi=300); plt.close()

# 图3：可见度随时间
df2 = df.copy()
df2["clip_start_local"] = pd.to_datetime(df2["clip_start_local"], format="%H:%M")
df2.plot(x="clip_start_local", y="panda_visibility", marker="o", legend=False)
plt.title("Panda Visibility Over Time"); plt.xlabel("Time"); plt.ylabel("Visibility (1–3)")
plt.savefig("assets/figures/visibility_trend.png", dpi=300); plt.close()

print("Done. Saved to assets/figures/")
