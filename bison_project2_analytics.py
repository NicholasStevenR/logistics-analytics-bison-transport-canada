"""Bison Transport Canada -- Project 2: Cargo Insurance & Claims | Chart F | Seed 1161"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, os
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng = np.random.default_rng(1161)
base_cr=3.3; noise_cr=rng.normal(0,0.14,24)
claim_y1=np.array([base_cr+0.23*np.sin(2*np.pi*i/12)+noise_cr[i] for i in range(12)])
claim_y2=np.array([base_cr*0.93+0.19*np.sin(2*np.pi*i/12)+noise_cr[i+12]*0.8 for i in range(12)])
claim_y1[8]=4.6; claim_y2[8]=4.2
modes=["Air","LCL","FCL","Road"]; rates_y1=[0.68,0.63,0.44,0.53]; rates_y2=[0.64,0.59,0.48,0.57]
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
for ax in [ax1,ax2]: ax.set_facecolor(LGREY)
ax1.plot(range(12),claim_y1,color=RED,marker='o',markersize=3,linewidth=1.8,label='Y1 Claim Rate')
ax1.plot(range(12),claim_y2,color=TEAL,marker='s',markersize=3,linewidth=1.8,label='Y2 Claim Rate')
ax1.set_title("Monthly Cargo Claim Rate -- Bison Transport Canada",color=NAVY,fontweight='bold',fontsize=10)
ax1.set_xlabel("Month",color=SLATE); ax1.set_ylabel("Claim Rate (%)",color=SLATE)
ax1.set_xticks(range(12)); ax1.set_xticklabels(["J","F","M","A","M","J","J","A","S","O","N","D"],fontsize=8)
ax1.legend(fontsize=8); ax1.tick_params(colors=SLATE)
ax1.annotate("Sep Y1\n4.6%",xy=(8,claim_y1[8]),xytext=(6.5,4.8),fontsize=7,color=RED,arrowprops=dict(arrowstyle='->',color=RED,lw=0.8))
ax1.annotate("Sep Y2\n4.2%",xy=(8,claim_y2[8]),xytext=(9.5,4.4),fontsize=7,color=TEAL,arrowprops=dict(arrowstyle='->',color=TEAL,lw=0.8))
for spine in ax1.spines.values(): spine.set_color('#CCCCCC')
x_m=np.arange(len(modes))
ax2.bar(x_m-0.18,rates_y1,width=0.35,color=AMBER,alpha=0.85,label='Y1 Rate/Shipment',edgecolor='white')
ax2.bar(x_m+0.18,rates_y2,width=0.35,color=TEAL,alpha=0.85,label='Y2 Rate/Shipment',edgecolor='white')
ax2.set_title("Insurance Cost Rate by Transport Mode",color=NAVY,fontweight='bold',fontsize=10)
ax2.set_xlabel("Mode",color=SLATE); ax2.set_ylabel("Rate (% of Cargo Value)",color=SLATE)
ax2.set_xticks(x_m); ax2.set_xticklabels(modes,fontsize=9,color=SLATE)
ax2.tick_params(colors=SLATE); ax2.legend(fontsize=8)
for spine in ax2.spines.values(): spine.set_color('#CCCCCC')
plt.tight_layout(pad=1.5)
out=os.path.join(os.path.dirname(__file__),"chart_p2.png")
plt.savefig(out,dpi=150,bbox_inches='tight',facecolor=LGREY); plt.close(); print(f"Saved: {out}")
