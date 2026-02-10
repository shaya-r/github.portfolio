import pandas as pd
import numpy as np
from sklearn.covariance import EllipticEnvelope
import matplotlib.pyplot as plt
from scipy.stats import chi2

# Load dataset
path = "/Users/shayaraziorrouh/Desktop/Datamining/"
data = pd.read_csv(path + "fraud_homework_features.csv")

# Columns
columns = ['Transaction_Amount', 'Items_in_Cart', 'IP_Reputation_Score', 'Transaction_vs_Avg']

# Replace NaN with median
data[columns] = data[columns].fillna(data[columns].median())

# Shift negative values to positive
shift = np.where(data[columns].min() <= 0, np.abs(data[columns].min()) + 1, 0)
df_log = np.log1p(data[columns] + shift)




# Standardize
df_std = (df_log - df_log.mean()) / df_log.std()


# Robust Mahalanobis / Outlier detection
env = EllipticEnvelope(contamination=0.05).fit(df_std)
df_outlier = data.copy()

df_outlier['is_fraud'] = env.predict(df_std) == -1

# Count outliers
num_outliers = df_outlier['is_fraud'].sum()
print("Total number of robust outliers:", num_outliers)


#Plot
Mana_MCD_log = np.log1p(env.dist_)  # log-transformed distances
threshold_log = np.log1p(np.sqrt(chi2.ppf(0.95, df_std.shape[1])))

plt.figure(figsize=(20, 10))
plt.scatter(np.arange(len(Mana_MCD_log))[~df_outlier['is_fraud']], Mana_MCD_log[~df_outlier['is_fraud']], color='black', alpha=0.5, s=20, label='Normal')
plt.scatter(np.arange(len(Mana_MCD_log))[df_outlier['is_fraud']], Mana_MCD_log[df_outlier['is_fraud']], color='red', s=50, label='Outlier')
plt.axhline(threshold_log, color='red', linestyle='--', linewidth=1.5, label='95% Threshold')
plt.axhline(0, color='blue', linestyle='--', linewidth=1.5, label='Baseline')
plt.xlabel("Transaction Index", fontsize=18)
plt.ylabel("Log-transformed Robust Mahalanobis Distance", fontsize=20)
plt.title("Outlier Detection using Robust Mahalanobis (EllipticEnvelope)", fontsize=22)
plt.legend(fontsize=16)
plt.tick_params(axis='both', labelsize=16)
plt.show()

#CSV File
df_outlier[['is_fraud']].astype(int).to_csv("predictions_shaya_raziorrouh.csv", header=False, index=False)
