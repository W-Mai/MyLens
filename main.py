import math

import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei']

data = {
    '镜头': ['适马 12-24', '雅西卡 45 f1.7', '尼康 50 1.4G', '尼克尔 24-70 f4', '铭匠 35 f1.4 APS-C',
             '腾龙 70-300 f5.6', 'LightWidow 420-800 f8', '沧野 1250 f22'],
    '最小焦距': [12, 45, 50, 24, 35, 70, 420, 1250],
    '最大焦距': [24, 45, 50, 70, 35, 300, 800, 1250],
    '最大光圈最大': [4.5, 1.7, 1.4, 4.0, 1.4, 5.6, 8.0, 22.0],
    '最大光圈最小': [5.6, 1.7, 1.4, 4.0, 1.4, 8, 8.0, 22.0],
}

all_focal_lengths = sorted(set(data['最小焦距'] + data['最大焦距']))
all_apertures = sorted(set(data['最大光圈最大'] + data['最大光圈最小']))

df = pd.DataFrame(data)

plt.figure(figsize=(10, 6))
ax = plt.axes()

for i, row in df.iterrows():
    y = row['最大光圈最大']
    width = row['最大焦距'] - row['最小焦距']
    if width == 0:
        width = math.log(row['最小焦距'], 35)
    height = row["最大光圈最小"] - row["最大光圈最大"]
    if height == 0:
        height = math.log(row['最大光圈最大'], 4)
    plt.barh(y=y, height=height, left=row['最小焦距'], width=width, align='edge')
    plt.text(row['最小焦距'] + width / 2, y,
             f"{row['镜头']}", ha='center', va='bottom')

plt.xlabel("焦距 (mm)")

ax.set_xscale('log', base=math.sqrt(2))
ax.set_xlim(8, 2048)
ax.set_xticks(all_focal_lengths)
ax.set_xticklabels(all_focal_lengths)

ax.set_yscale('log', base=math.sqrt(2))
ax.set_ylim(0.95, 44)
ax.set_yticks(all_apertures)
ax.set_yticklabels(all_apertures)

handles, labels = ax.get_legend_handles_labels()
by_label = dict(zip(labels, handles))
ax.legend(by_label.values(), by_label.keys(),
          loc='upper left', bbox_to_anchor=(1.02, 1), frameon=False)

plt.tight_layout()

plt.title("我的镜头")
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
