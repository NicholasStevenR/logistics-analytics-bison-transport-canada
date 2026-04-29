"""Bison Transport Canada -- Project 1: CUSMA HS Classification & Duty | Chart C | Seed 1160"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, os
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng = np.random.default_rng(1160)
chapters=["Ch.87","Ch.84","Ch.85","Ch.39","Ch.76","Ch.73","Ch.72","Ch.48"]
quantities=[2900,1950,1350,880,600,420,260,140]
duty_before=[6.5,2.5,5.5,6.5,6.5,3.5,6.5,6.0]; duty_after=[0.0]*8
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
for ax in [ax1,ax2]: ax.set_facecolor(LGREY)
colors_c=[NAVY,TEAL,AMBER,SLATE,RED,"#5C6BC0","#26A69A","#8D6E63"]
bars=ax1.bar(chapters,quantities,color=colors_c,edgecolor='white',linewidth=0.7)
ax1.set_title("HS Chapter Shipment Volume -- CUSMA Imports",color=NAVY,fontweight='bold',fontsize=10)
ax1.set_xlabel("HS Chapter",color=SLATE); ax1.set_ylabel("Shipment Units",color=SLATE)
ax1.tick_params(colors=SLATE,labelsize=8)
for spine in ax1.spines.values(): spine.set_color('#CCCCCC')
for bar,qty in zip(bars,quantities):
    ax1.text(bar.get_x()+bar.get_width()/2,bar.get_height()+30,f"{qty:,}",ha='center',va='bottom',fontsize=7,color=NAVY,fontweight='bold')
x_ch=np.arange(len(chapters))
ax2.bar(x_ch-0.18,duty_before,width=0.35,color=RED,alpha=0.85,label='Pre-CUSMA',edgecolor='white')
ax2.bar(x_ch+0.18,duty_after,width=0.35,color=TEAL,alpha=0.85,label='Post-CUSMA',edgecolor='white')
ax2.set_title("Duty Rate Before vs After CUSMA",color=NAVY,fontweight='bold',fontsize=10)
ax2.set_xlabel("HS Chapter",color=SLATE); ax2.set_ylabel("Duty Rate (%)",color=SLATE)
ax2.set_xticks(x_ch); ax2.set_xticklabels(chapters,fontsize=8,color=SLATE)
ax2.tick_params(colors=SLATE,labelsize=8); ax2.legend(fontsize=8)
for spine in ax2.spines.values(): spine.set_color('#CCCCCC')
plt.tight_layout(pad=1.5)
out=os.path.join(os.path.dirname(__file__),"chart_p1.png")
plt.savefig(out,dpi=150,bbox_inches='tight',facecolor=LGREY); plt.close(); print(f"Saved: {out}")
